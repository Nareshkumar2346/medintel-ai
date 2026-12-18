import re
import logging
import urllib.parse
from typing import List, Tuple, Dict, Any
from .base_client import execute_http_get, RetrievalException
from .evidence_models import EvidenceItem, SourceType, SourceConsultationStatus

logger = logging.getLogger("medlineplus_client")

MEDLINEPLUS_CONNECT_URL = "https://connect.medlineplus.gov/service"
SOURCE_NAME = "National Library of Medicine (MedlinePlus)"


def _clean_html_text(html_str: str) -> str:
    """Strips HTML tags and normalizes whitespace."""
    clean = re.sub(r"<[^>]+>", " ", html_str)
    return " ".join(clean.split()).strip()


class MedlinePlusClient:

    def __init__(self, base_url: str = MEDLINEPLUS_CONNECT_URL, timeout: float = 6.0):
        self.base_url = base_url
        self.timeout = timeout

    def fetch_patient_guidance(self, drug_name: str) -> Tuple[List[EvidenceItem], SourceConsultationStatus]:
        """Queries MedlinePlus Connect for patient-oriented medication education."""
        clean_name = drug_name.strip()
        encoded_name = urllib.parse.quote(clean_name)
        url = (
            f"{self.base_url}?mainSearchCriteria.v.cs=2.16.840.1.113883.6.88"
            f"&mainSearchCriteria.v.dn={encoded_name}"
            f"&knowledgeResponseType=application/json"
        )

        try:
            status_code, data, elapsed_ms = execute_http_get(
                url=url,
                source_name=SOURCE_NAME,
                timeout=self.timeout
            )

            feed = data.get("feed", {})
            entries = feed.get("entry", [])

            if status_code == 404 or not entries:
                return [], SourceConsultationStatus(
                    source_name=SOURCE_NAME,
                    status="NO_DATA",
                    endpoint_used=url,
                    response_time_ms=elapsed_ms,
                    records_retrieved=0,
                )

            items: List[EvidenceItem] = []
            for entry in entries[:2]:
                title = entry.get("title", {}).get("_value", f"{clean_name} Patient Summary")
                updated_date = entry.get("updated", {}).get("_value")

                # Extract alternate web URL
                links = entry.get("link", [])
                source_url = "https://medlineplus.gov"
                for link in links:
                    if link.get("rel") == "alternate":
                        source_url = link.get("href", source_url)
                        break

                # Extract summary text
                summary_raw = entry.get("summary", {}).get("_value", "")
                summary_clean = _clean_html_text(summary_raw)[:1000]

                if summary_clean:
                    items.append(EvidenceItem(
                        source_name=SOURCE_NAME,
                        source_type=SourceType.PATIENT_EDUCATION,
                        source_url=source_url,
                        section="Patient Medication Education",
                        content=f"{title}: {summary_clean}",
                        update_date=updated_date,
                        drug_name=clean_name,
                        is_direct_quote=False,
                    ))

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
