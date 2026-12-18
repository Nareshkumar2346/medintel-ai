import time
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from typing import List, Optional, Tuple, Dict, Any

from .evidence_models import (
    EvidenceBundle,
    EvidenceStatus,
    EvidenceItem,
    SourceConsultationStatus,
    SourceType,
)
from .evidence_cache import global_evidence_cache
from .base_client import DEFAULT_TIMEOUT_SEC
from .openfda_client import OpenFDAClient
from .dailymed_client import DailyMedClient
from .medlineplus_client import MedlinePlusClient
from .drug_identifier import DrugIdentifier

logger = logging.getLogger("evidence_retriever")


class MedicalEvidenceRetriever:

    def __init__(
        self,
        openfda_client: Optional[OpenFDAClient] = None,
        dailymed_client: Optional[DailyMedClient] = None,
        medlineplus_client: Optional[MedlinePlusClient] = None,
        drug_identifier: Optional[DrugIdentifier] = None,
    ):
        self.openfda = openfda_client or OpenFDAClient()
        self.dailymed = dailymed_client or DailyMedClient()
        self.medlineplus = medlineplus_client or MedlinePlusClient()
        self.identifier = drug_identifier or DrugIdentifier()

    def retrieve_evidence_for_query(
        self,
        query: str,
        explicit_drugs: Optional[List[str]] = None,
        bypass_cache: bool = False
    ) -> EvidenceBundle:
        """
        Coordinates full evidence retrieval pipeline:
        1. Cache lookup
        2. Drug identification & disambiguation
        3. Parallel source queries (openFDA, DailyMed, MedlinePlus)
        4. Evidence aggregation, deduplication, and status assignment
        """
        clean_query = query.strip()
        cache_key = f"{clean_query}__" + "_".join(sorted(explicit_drugs or []))

        if not bypass_cache:
            cached = global_evidence_cache.get(cache_key)
            if cached is not None:
                logger.info(f"Returning cached evidence bundle for '{clean_query}'")
                return cached

        retrieval_timestamp = datetime.now(timezone.utc).isoformat()

        # Step 1: Identify drugs
        identified_drugs = [d.strip() for d in explicit_drugs] if explicit_drugs else []
        is_ambiguous = False
        candidates: List[str] = []

        if not identified_drugs:
            identified_drugs, is_ambiguous, candidates = self.identifier.identify_drugs_from_text(clean_query)

        # Handle Ambiguity
        if is_ambiguous and candidates:
            bundle = EvidenceBundle(
                query=clean_query,
                identified_drugs=[],
                status_state=EvidenceStatus.DRUG_IDENTITY_AMBIGUOUS,
                candidate_drugs=candidates,
                sources_consulted=[],
                evidence_items=[],
                retrieved_at=retrieval_timestamp,
                limitations=(
                    f"The medication term in your query is ambiguous and could refer to multiple distinct substances: "
                    f"{', '.join(candidates)}. Please specify the exact medication name."
                ),
            )
            return bundle

        # Handle Unrecognized
        if not identified_drugs:
            bundle = EvidenceBundle(
                query=clean_query,
                identified_drugs=[],
                status_state=EvidenceStatus.DRUG_NOT_RECOGNIZED,
                candidate_drugs=[],
                sources_consulted=[],
                evidence_items=[],
                retrieved_at=retrieval_timestamp,
                limitations="Unable to identify a recognized medication or active substance from the provided query.",
            )
            return bundle

        # Step 2: Query sources in parallel
        sources_consulted: List[SourceConsultationStatus] = []
        evidence_items: List[EvidenceItem] = []
        is_multi_drug = len(identified_drugs) >= 2

        futures = []
        with ThreadPoolExecutor(max_workers=5) as executor:
            if is_multi_drug:
                # Query pairwise interactions bidirectionally
                for i in range(len(identified_drugs)):
                    for j in range(i + 1, len(identified_drugs)):
                        d1 = identified_drugs[i]
                        d2 = identified_drugs[j]
                        # Forward openFDA
                        futures.append(executor.submit(self.openfda.fetch_interaction_evidence, d1, d2))
                        # Reverse openFDA (to capture labeling on second drug)
                        futures.append(executor.submit(self.openfda.fetch_interaction_evidence, d2, d1))

                # Also retrieve general label/warnings for each drug individually
                for drug in identified_drugs:
                    futures.append(executor.submit(self.openfda.fetch_label_by_drug, drug))
                    futures.append(executor.submit(self.dailymed.fetch_spl_by_drug, drug))
                    futures.append(executor.submit(self.medlineplus.fetch_patient_guidance, drug))
            else:
                drug = identified_drugs[0]
                futures.append(executor.submit(self.openfda.fetch_label_by_drug, drug))
                futures.append(executor.submit(self.dailymed.fetch_spl_by_drug, drug))
                futures.append(executor.submit(self.medlineplus.fetch_patient_guidance, drug))

            for future in as_completed(futures):
                try:
                    items, status = future.result()
                    sources_consulted.append(status)
                    evidence_items.extend(items)
                except Exception as e:
                    logger.error(f"Task execution error in evidence retrieval: {e}")

        # Deduplicate evidence items by content hash / prefix
        deduped_items = self._deduplicate_evidence(evidence_items)

        # Step 3: Determine overall evidence status & clinical severity
        status_state, limitations, supported_severity = self._evaluate_status_and_severity(
            identified_drugs, sources_consulted, deduped_items, is_multi_drug
        )

        bundle = EvidenceBundle(
            query=clean_query,
            identified_drugs=identified_drugs,
            status_state=status_state,
            candidate_drugs=[],
            sources_consulted=sources_consulted,
            evidence_items=deduped_items,
            interaction_concerns=self._extract_interaction_concerns(deduped_items),
            source_supported_severity=supported_severity,
            retrieved_at=retrieval_timestamp,
            is_multi_drug=is_multi_drug,
            limitations=limitations,
        )

        # Store in cache
        global_evidence_cache.set(cache_key, bundle)
        return bundle

    def _deduplicate_evidence(self, items: List[EvidenceItem]) -> List[EvidenceItem]:
        seen = set()
        deduped = []
        for item in items:
            key = (item.source_name, item.section, item.content[:80].lower())
            if key not in seen:
                seen.add(key)
                deduped.append(item)
        return deduped

    def _evaluate_status_and_severity(
        self,
        drugs: List[str],
        statuses: List[SourceConsultationStatus],
        items: List[EvidenceItem],
        is_multi_drug: bool
    ) -> Tuple[EvidenceStatus, str, Optional[str]]:
        # Check source availability
        success_count = sum(1 for s in statuses if s.status == "SUCCESS")
        unavailable_count = sum(1 for s in statuses if s.status in ("UNAVAILABLE", "TIMEOUT", "500", "502", "503"))

        if success_count == 0 and unavailable_count > 0:
            failed_sources = [s.source_name for s in statuses if s.status != "SUCCESS"]
            return (
                EvidenceStatus.SOURCE_UNAVAILABLE,
                f"External medical sources could not be reached ({', '.join(set(failed_sources))}). Please try again later.",
                None
            )

        if not items:
            consulted_names = ", ".join(sorted(set(s.source_name for s in statuses)))
            drug_str = " and ".join(drugs)
            return (
                EvidenceStatus.NO_RELEVANT_EVIDENCE_FOUND,
                (
                    f"Configured authoritative sources ({consulted_names}) returned no specific labeling or interaction records for {drug_str}. "
                    f"Absence of an online record does NOT guarantee safety or the absence of interaction risk. Consult a licensed pharmacist or physician."
                ),
                None
            )

        # Check for conflicting evidence (e.g. contraindicated in one label vs permitted in another)
        has_contraindication = any("contraindication" in item.section.lower() or "contraindicated" in item.content.lower() for item in items)
        has_boxed_warning = any("boxed warning" in item.section.lower() for item in items)

        # Compute source-supported severity (DO NOT FABRICATE LOW SEVERITY)
        severity = None
        if is_multi_drug:
            # Check if there is actual interaction evidence between the drugs
            has_interaction = any(
                (" + " in (item.drug_name or "")) or
                ("interaction" in item.section.lower() and any(d.lower() in item.content.lower() for d in drugs if d.lower() != (item.drug_name or "").lower())) or
                ("contraindication" in item.section.lower() and any(d.lower() in item.content.lower() for d in drugs if d.lower() != (item.drug_name or "").lower())) or
                ("boxed warning" in item.section.lower() and any(d.lower() in item.content.lower() for d in drugs if d.lower() != (item.drug_name or "").lower()))
                for item in items
            )
            if not has_interaction:
                consulted_names = ", ".join(sorted(set(s.source_name for s in statuses)))
                drug_str = " and ".join(drugs)
                return (
                    EvidenceStatus.NO_RELEVANT_EVIDENCE_FOUND,
                    (
                        f"Configured authoritative sources ({consulted_names}) returned no specific labeling or interaction records between {drug_str}. "
                        f"Absence of an online record does NOT guarantee safety or the absence of interaction risk. Consult a licensed pharmacist or physician."
                    ),
                    None
                )

            if has_boxed_warning or has_contraindication:
                severity = "High (FDA Boxed Warning / Contraindicated)"
            elif any("drug interactions" in item.section.lower() for item in items):
                severity = "Moderate (Clinical Interaction Noted in FDA Label)"
            else:
                severity = "Unspecified / Clinical Monitoring Advised"

        limitations = (
            "Evidence retrieved directly from U.S. FDA Drug Labeling, DailyMed, and MedlinePlus. "
            "Evidence is limited to published labeling and may not reflect individual clinical variables, organ function, or off-label use."
        )

        return EvidenceStatus.EVIDENCE_FOUND, limitations, severity

    def _extract_interaction_concerns(self, items: List[EvidenceItem]) -> List[str]:
        concerns = []
        for item in items:
            if "interaction" in item.section.lower() or "boxed warning" in item.section.lower():
                concerns.append(f"[{item.source_name} - {item.section}] {item.content[:240]}...")
        return concerns[:5]
