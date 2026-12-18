import logging
import urllib.parse
from typing import List, Optional, Tuple, Dict, Any
from .base_client import execute_http_get, RetrievalException
from .evidence_models import EvidenceItem, SourceType, SourceConsultationStatus

logger = logging.getLogger("openfda_client")

OPENFDA_LABEL_BASE_URL = "https://api.fda.gov/drug/label.json"
SOURCE_NAME = "U.S. FDA Drug Labeling (openFDA)"


def _format_fda_date(date_str: Optional[str]) -> Optional[str]:
    """Converts YYYYMMDD to YYYY-MM-DD."""
    if date_str and len(date_str) == 8 and date_str.isdigit():
        return f"{date_str[:4]}-{date_str[4:6]}-{date_str[6:8]}"
    return date_str


class OpenFDAClient:

    def __init__(self, base_url: str = OPENFDA_LABEL_BASE_URL, timeout: float = 6.0):
        self.base_url = base_url
        self.timeout = timeout

    def fetch_label_by_drug(self, drug_name: str) -> Tuple[List[EvidenceItem], SourceConsultationStatus]:
        """Retrieves official labeling sections for a single drug."""
        clean_name = drug_name.strip()
        encoded_term = urllib.parse.quote(f'"{clean_name}"')
        query = f'search=(openfda.generic_name:{encoded_term}+openfda.brand_name:{encoded_term}+openfda.substance_name:{encoded_term})&limit=1'
        url = f"{self.base_url}?{query}"

        try:
            status_code, data, elapsed_ms = execute_http_get(
                url=url,
                source_name=SOURCE_NAME,
                timeout=self.timeout
            )

            if status_code == 404 or not data.get("results"):
                return [], SourceConsultationStatus(
                    source_name=SOURCE_NAME,
                    status="NO_DATA",
                    endpoint_used=url,
                    response_time_ms=elapsed_ms,
                    records_retrieved=0,
                )

            result = data["results"][0]
            items = self._parse_label_sections(result, clean_name)

            return items, SourceConsultationStatus(
                source_name=SOURCE_NAME,
                status="SUCCESS",
                endpoint_used=url,
                response_time_ms=elapsed_ms,
                records_retrieved=len(items),
            )

        except RetrievalException as e:
            return [], SourceConsultationStatus(
                source_name=SOURCE_NAME,
                status=getattr(e, "status_code", "UNAVAILABLE") or "UNAVAILABLE",
                endpoint_used=url,
                error_message=str(e),
            )

    def fetch_interaction_evidence(self, drug_a: str, drug_b: str) -> Tuple[List[EvidenceItem], SourceConsultationStatus]:
        """
        Retrieves interaction evidence where drug_a's official label explicitly references drug_b.
        """
        clean_a = drug_a.strip()
        clean_b = drug_b.strip()

        encoded_a = urllib.parse.quote(f'"{clean_a}"')
        encoded_b = urllib.parse.quote(f'"{clean_b}"')

        # Search drug_a label mentioning drug_b in drug_interactions, warnings, or contraindications
        query = f'search=(openfda.generic_name:{encoded_a}+openfda.brand_name:{encoded_a})+AND+(drug_interactions:{encoded_b}+boxed_warning:{encoded_b}+contraindications:{encoded_b})&limit=1'
        url = f"{self.base_url}?{query}"

        try:
            status_code, data, elapsed_ms = execute_http_get(
                url=url,
                source_name=SOURCE_NAME,
                timeout=self.timeout
            )

            if status_code == 404 or not data.get("results"):
                return [], SourceConsultationStatus(
                    source_name=SOURCE_NAME,
                    status="NO_DATA",
                    endpoint_used=url,
                    response_time_ms=elapsed_ms,
                    records_retrieved=0,
                )

            result = data["results"][0]
            items = self._parse_interaction_sections(result, clean_a, clean_b)

            return items, SourceConsultationStatus(
                source_name=SOURCE_NAME,
                status="SUCCESS" if items else "NO_DATA",
                endpoint_used=url,
                response_time_ms=elapsed_ms,
                records_retrieved=len(items),
            )

        except RetrievalException as e:
            return [], SourceConsultationStatus(
                source_name=SOURCE_NAME,
                status=getattr(e, "status_code", "UNAVAILABLE") or "UNAVAILABLE",
                endpoint_used=url,
                error_message=str(e),
            )

    def _parse_label_sections(self, result: Dict[str, Any], query_drug: str) -> List[EvidenceItem]:
        items: List[EvidenceItem] = []
        eff_date = _format_fda_date(result.get("effective_time"))
        spl_id = result.get("id") or ""
        source_url = f"https://api.fda.gov/drug/label.json?search=id:{spl_id}" if spl_id else "https://labels.fda.gov"

        # 1. Boxed Warning (Highest priority)
        if "boxed_warning" in result and result["boxed_warning"]:
            text = " ".join(result["boxed_warning"])[:1200].strip()
            items.append(EvidenceItem(
                source_name=SOURCE_NAME,
                source_type=SourceType.OFFICIAL_LABEL,
                source_url=source_url,
                section="Boxed Warning",
                content=text,
                update_date=eff_date,
                drug_name=query_drug,
                is_direct_quote=True,
            ))

        # 2. Contraindications
        if "contraindications" in result and result["contraindications"]:
            text = " ".join(result["contraindications"])[:1000].strip()
            items.append(EvidenceItem(
                source_name=SOURCE_NAME,
                source_type=SourceType.OFFICIAL_LABEL,
                source_url=source_url,
                section="Contraindications",
                content=text,
                update_date=eff_date,
                drug_name=query_drug,
                is_direct_quote=True,
            ))

        # 3. Drug Interactions
        if "drug_interactions" in result and result["drug_interactions"]:
            text = " ".join(result["drug_interactions"])[:1200].strip()
            items.append(EvidenceItem(
                source_name=SOURCE_NAME,
                source_type=SourceType.OFFICIAL_LABEL,
                source_url=source_url,
                section="Drug Interactions",
                content=text,
                update_date=eff_date,
                drug_name=query_drug,
                is_direct_quote=True,
            ))

        # 4. Warnings and Cautions
        warnings_sec = result.get("warnings_and_cautions") or result.get("warnings")
        if warnings_sec:
            text = " ".join(warnings_sec)[:1000].strip()
            items.append(EvidenceItem(
                source_name=SOURCE_NAME,
                source_type=SourceType.OFFICIAL_LABEL,
                source_url=source_url,
                section="Warnings and Precautions",
                content=text,
                update_date=eff_date,
                drug_name=query_drug,
                is_direct_quote=True,
            ))

        return items

    def _parse_interaction_sections(self, result: Dict[str, Any], drug_a: str, drug_b: str) -> List[EvidenceItem]:
        items: List[EvidenceItem] = []
        eff_date = _format_fda_date(result.get("effective_time"))
        spl_id = result.get("id") or ""
        source_url = f"https://api.fda.gov/drug/label.json?search=id:{spl_id}" if spl_id else "https://labels.fda.gov"
        target_term = drug_b.lower()

        # Check drug_interactions section
        if "drug_interactions" in result:
            matched_sentences = []
            for block in result["drug_interactions"]:
                if target_term in block.lower():
                    matched_sentences.append(block[:1200].strip())
            if matched_sentences:
                items.append(EvidenceItem(
                    source_name=SOURCE_NAME,
                    source_type=SourceType.OFFICIAL_LABEL,
                    source_url=source_url,
                    section=f"Drug Interactions ({drug_a} Label)",
                    content=" ".join(matched_sentences),
                    update_date=eff_date,
                    drug_name=f"{drug_a} + {drug_b}",
                    is_direct_quote=True,
                ))

        # Check boxed_warning for cross-mention
        if "boxed_warning" in result:
            matched = [b[:1000].strip() for b in result["boxed_warning"] if target_term in b.lower()]
            if matched:
                items.append(EvidenceItem(
                    source_name=SOURCE_NAME,
                    source_type=SourceType.OFFICIAL_LABEL,
                    source_url=source_url,
                    section=f"Boxed Warning ({drug_a} Label)",
                    content=" ".join(matched),
                    update_date=eff_date,
                    drug_name=f"{drug_a} + {drug_b}",
                    is_direct_quote=True,
                ))

        # Check contraindications for cross-mention
        if "contraindications" in result:
            matched = [c[:1000].strip() for c in result["contraindications"] if target_term in c.lower()]
            if matched:
                items.append(EvidenceItem(
                    source_name=SOURCE_NAME,
                    source_type=SourceType.OFFICIAL_LABEL,
                    source_url=source_url,
                    section=f"Contraindications ({drug_a} Label)",
                    content=" ".join(matched),
                    update_date=eff_date,
                    drug_name=f"{drug_a} + {drug_b}",
                    is_direct_quote=True,
                ))

        return items
