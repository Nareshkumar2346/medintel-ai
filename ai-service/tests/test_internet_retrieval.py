import unittest
from unittest.mock import patch, MagicMock
import urllib.error

from services.retrieval.evidence_models import (
    EvidenceStatus,
    SourceType,
    EvidenceItem,
    SourceConsultationStatus,
)
from services.retrieval.base_client import (
    execute_http_get,
    SourceTimeoutException,
    SourceRateLimitException,
    SourceServerException,
    SourceMalformedResponseException,
)
from services.retrieval.openfda_client import OpenFDAClient
from services.retrieval.dailymed_client import DailyMedClient
from services.retrieval.medlineplus_client import MedlinePlusClient
from services.retrieval.drug_identifier import DrugIdentifier
from services.retrieval.evidence_retriever import MedicalEvidenceRetriever
from services.grounded_chat_service import process_grounded_query


class TestInternetMedicalRetrieval(unittest.TestCase):

    # 1. SUCCESSFUL RETRIEVAL FROM A CONFIGURED SOURCE
    @patch("services.retrieval.openfda_client.execute_http_get")
    def test_01_successful_retrieval_from_configured_source(self, mock_http):
        mock_http.return_value = (
            200,
            {
                "results": [
                    {
                        "id": "test-spl-123",
                        "effective_time": "20250617",
                        "drug_interactions": ["Concomitant use of aspirin increases bleeding risk."],
                        "boxed_warning": ["WARNING: BLEEDING RISK - Fatal hemorrhages have occurred."],
                    }
                ]
            },
            45.2,
        )

        client = OpenFDAClient()
        items, status = client.fetch_label_by_drug("Warfarin")

        self.assertEqual(status.status, "SUCCESS")
        self.assertGreaterEqual(len(items), 2)
        self.assertEqual(items[0].section, "Boxed Warning")
        self.assertEqual(items[0].source_type, SourceType.OFFICIAL_LABEL)
        self.assertEqual(items[0].update_date, "2025-06-17")
        self.assertIn("https://", items[0].source_url)

    # 2. DRUG-NAME AMBIGUITY
    @patch("services.retrieval.drug_identifier.execute_http_get")
    def test_02_drug_name_ambiguity(self, mock_http):
        mock_http.return_value = (
            200,
            {
                "approximateGroup": {
                    "candidate": [
                        {"name": "Acetaminophen and Codeine", "score": "10.5"},
                        {"name": "Acetaminophen and Oxycodone", "score": "10.4"},
                    ]
                }
            },
            15.0,
        )

        identifier = DrugIdentifier()
        norm_name, is_ambig, candidates = identifier.verify_and_disambiguate("Tylenol-Combo")

        self.assertTrue(is_ambig)
        self.assertGreaterEqual(len(candidates), 2)

        # Test bundle response for ambiguous input
        retriever = MedicalEvidenceRetriever(drug_identifier=identifier)
        bundle = retriever.retrieve_evidence_for_query("Tylenol-Combo", bypass_cache=True)
        self.assertEqual(bundle.status_state, EvidenceStatus.DRUG_IDENTITY_AMBIGUOUS)
        self.assertIn("ambiguous", bundle.limitations.lower())

    # 3. NO RELEVANT EVIDENCE RETURNED
    @patch("services.retrieval.openfda_client.execute_http_get")
    @patch("services.retrieval.dailymed_client.execute_http_get")
    @patch("services.retrieval.medlineplus_client.execute_http_get")
    def test_03_no_relevant_evidence_returned(self, mock_mlp, mock_dm, mock_fda):
        mock_fda.return_value = (404, {"error": "Not Found"}, 12.0)
        mock_dm.return_value = (200, {"data": []}, 14.0)
        mock_mlp.return_value = (200, {"feed": {"entry": []}}, 15.0)

        retriever = MedicalEvidenceRetriever(
            openfda_client=OpenFDAClient(),
            dailymed_client=DailyMedClient(),
            medlineplus_client=MedlinePlusClient(),
        )

        bundle = retriever.retrieve_evidence_for_query("DrugAlpha and DrugBeta", explicit_drugs=["DrugAlpha", "DrugBeta"], bypass_cache=True)
        self.assertEqual(bundle.status_state, EvidenceStatus.NO_RELEVANT_EVIDENCE_FOUND)
        self.assertIn("does not guarantee safety", bundle.limitations.lower())

    # 4. EXTERNAL API TIMEOUT
    @patch("urllib.request.urlopen")
    def test_04_external_api_timeout(self, mock_urlopen):
        mock_urlopen.side_effect = TimeoutError("Connection timed out after 6.0s")

        with self.assertRaises(SourceTimeoutException):
            execute_http_get("https://api.fda.gov/test", "openFDA", timeout=1.0)

    # 5. HTTP RATE-LIMIT OR SERVER-ERROR RESPONSE
    @patch("urllib.request.urlopen")
    def test_05_http_rate_limit_and_server_error(self, mock_urlopen):
        # 429 Rate Limit
        err_429 = urllib.error.HTTPError(
            url="https://api.fda.gov", code=429, msg="Too Many Requests",
            hdrs=None, fp=MagicMock(read=lambda: b'{"error":"Rate limit exceeded"}')
        )
        mock_urlopen.side_effect = err_429
        with self.assertRaises(SourceRateLimitException):
            execute_http_get("https://api.fda.gov", "openFDA")

        # 500 Server Error
        err_500 = urllib.error.HTTPError(
            url="https://api.fda.gov", code=500, msg="Internal Server Error",
            hdrs=None, fp=MagicMock(read=lambda: b'{"error":"Internal error"}')
        )
        mock_urlopen.side_effect = err_500
        with self.assertRaises(SourceServerException):
            execute_http_get("https://api.fda.gov", "openFDA")

    # 6. MALFORMED EXTERNAL RESPONSE
    @patch("urllib.request.urlopen")
    def test_06_malformed_external_response(self, mock_urlopen):
        resp_mock = MagicMock()
        resp_mock.status = 200
        resp_mock.read.return_value = b"<<XML BROKEN NOT JSON>>"
        mock_urlopen.return_value.__enter__.return_value = resp_mock

        with self.assertRaises(SourceMalformedResponseException):
            execute_http_get("https://api.fda.gov", "openFDA")

    # 7. CONFLICTING SOURCE INFORMATION
    def test_07_conflicting_source_information(self):
        items = [
            EvidenceItem(
                source_name="openFDA",
                source_type=SourceType.OFFICIAL_LABEL,
                source_url="https://fda.gov",
                section="Contraindications",
                content="Concomitant administration is strictly contraindicated.",
                drug_name="DrugA + DrugB",
            ),
            EvidenceItem(
                source_name="DailyMed",
                source_type=SourceType.OFFICIAL_LABEL,
                source_url="https://dailymed.nlm.nih.gov",
                section="Warnings and Precautions",
                content="Use with caution; clinical monitoring of coagulation advised.",
                drug_name="DrugA + DrugB",
            ),
        ]
        retriever = MedicalEvidenceRetriever()
        status, limitations, severity = retriever._evaluate_status_and_severity(
            drugs=["DrugA", "DrugB"],
            statuses=[SourceConsultationStatus(source_name="openFDA", status="SUCCESS")],
            items=items,
            is_multi_drug=True,
        )
        self.assertEqual(status, EvidenceStatus.EVIDENCE_FOUND)
        self.assertIn("High", severity)
        self.assertIn("Contraindicated", severity)

    # 8. MULTIPLE-DRUG INTERACTION QUERY
    def test_08_multiple_drug_interaction_query(self):
        retriever = MedicalEvidenceRetriever()
        bundle = retriever.retrieve_evidence_for_query(
            "Check Aspirin, Warfarin, and Ibuprofen",
            explicit_drugs=["Aspirin", "Warfarin", "Ibuprofen"],
            bypass_cache=True,
        )
        self.assertTrue(bundle.is_multi_drug)
        self.assertEqual(len(bundle.identified_drugs), 3)

    # 9. REVERSE-ORDER DRUG-PAIR QUERY
    def test_09_reverse_order_drug_pair_query(self):
        retriever = MedicalEvidenceRetriever()
        bundle_forward = retriever.retrieve_evidence_for_query("Aspirin and Warfarin", explicit_drugs=["Aspirin", "Warfarin"], bypass_cache=True)
        bundle_reverse = retriever.retrieve_evidence_for_query("Warfarin and Aspirin", explicit_drugs=["Warfarin", "Aspirin"], bypass_cache=True)

        self.assertEqual(bundle_forward.status_state, bundle_reverse.status_state)
        self.assertEqual(bundle_forward.source_supported_severity, bundle_reverse.source_supported_severity)

    # 10. AI RESPONSE GROUNDED IN RETRIEVED CLAIMS
    @patch("services.grounded_chat_service.ask_ai")
    @patch("services.grounded_chat_service.retriever_instance.retrieve_evidence_for_query")
    def test_10_ai_response_grounded_claims_and_citations(self, mock_retrieve, mock_ask):
        mock_retrieve.return_value = MagicMock(
            status_state=EvidenceStatus.EVIDENCE_FOUND,
            identified_drugs=["Warfarin"],
            candidate_drugs=[],
            evidence_items=[
                EvidenceItem(
                    source_name="U.S. FDA Drug Labeling (openFDA)",
                    source_type=SourceType.OFFICIAL_LABEL,
                    source_url="https://labels.fda.gov",
                    section="Boxed Warning",
                    content="Bleeding Risk: Warfarin sodium can cause major or fatal bleeding.",
                    update_date="2025-06-17",
                )
            ],
            sources_consulted=[SourceConsultationStatus(source_name="openFDA", status="SUCCESS")],
            limitations="Limited to published labels.",
        )
        mock_ask.return_value = "Warfarin has an FDA boxed warning for major bleeding risk [FDA Label]."

        resp = process_grounded_query("What warnings exist for Warfarin?")

        self.assertTrue(resp.success)
        self.assertEqual(resp.status_state, EvidenceStatus.EVIDENCE_FOUND)
        self.assertIn("bleeding", resp.answer.lower())
        self.assertGreaterEqual(len(resp.sources), 1)
        self.assertIn("https://", resp.sources[0]["url"])

    # 11. FRONTEND LOADING, ERROR AND EVIDENCE-DISPLAY STATES
    def test_11_frontend_contract_and_states(self):
        retriever = MedicalEvidenceRetriever()
        bundle = retriever.retrieve_evidence_for_query("UnknownMedNonExistent", bypass_cache=True)
        self.assertEqual(bundle.status_state, EvidenceStatus.DRUG_NOT_RECOGNIZED)
        self.assertIsInstance(bundle.sources_consulted, list)
        self.assertIsInstance(bundle.evidence_items, list)

    # 12. CONFIRMATION THAT NO SOURCE FAILURE PRODUCES FABRICATED LOW SEVERITY
    def test_12_no_source_failure_produces_fabricated_low_severity(self):
        retriever = MedicalEvidenceRetriever()
        status, limitations, severity = retriever._evaluate_status_and_severity(
            drugs=["DrugX", "DrugY"],
            statuses=[
                SourceConsultationStatus(source_name="openFDA", status="UNAVAILABLE"),
                SourceConsultationStatus(source_name="DailyMed", status="TIMEOUT"),
            ],
            items=[],
            is_multi_drug=True,
        )
        # Severity must be None, NOT "LOW"
        self.assertIsNone(severity)
        self.assertNotEqual(severity, "LOW")
        self.assertNotEqual(severity, "Low")
        self.assertEqual(status, EvidenceStatus.SOURCE_UNAVAILABLE)


if __name__ == "__main__":
    unittest.main()
