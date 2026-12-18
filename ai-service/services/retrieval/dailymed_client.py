import logging
import urllib.parse
from typing import List, Tuple, Dict, Any
from .base_client import execute_http_get, RetrievalException
from .evidence_models import EvidenceItem, SourceType, SourceConsultationStatus

logger = logging.getLogger("dailymed_client")

DAILYMED_SPLS_URL = "https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json"
SOURCE_NAME = "National Library of Medicine (DailyMed)"


class DailyMedClient:

    def __init__(self, base_url: str = DAILYMED_SPLS_URL, timeout: float = 6.0):
        self.base_url = base_url
        self.timeout = timeout

    def fetch_spl_by_drug(self, drug_name: str, max_records: int = 2) -> Tuple[List[EvidenceItem], SourceConsultationStatus]:
        """Queries DailyMed SPL metadata for the given drug name."""
        clean_name = drug_name.strip()
        encoded_name = urllib.parse.quote(clean_name)
        url = f"{self.base_url}?drug_name={encoded_name}&pagesize={max_records}"

        try:
            status_code, data, elapsed_ms = execute_http_get(
                url=url,
                source_name=SOURCE_NAME,
                timeout=self.timeout
            )

            results = data.get("data", [])
            if status_code == 404 or not results:
                return [], SourceConsultationStatus(
                    source_name=SOURCE_NAME,
                    status="NO_DATA",
                    endpoint_used=url,
                    response_time_ms=elapsed_ms,
                    records_retrieved=0,
                )

            items: List[EvidenceItem] = []
            for spl in results[:max_records]:
                setid = spl.get("setid")
                title = spl.get("title", f"{clean_name} SPL")
                pub_date = spl.get("published_date")
                spl_url = f"https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid={setid}" if setid else "https://dailymed.nlm.nih.gov"

                items.append(EvidenceItem(
                    source_name=SOURCE_NAME,
                    source_type=SourceType.OFFICIAL_LABEL,
                    source_url=spl_url,
                    section="Structured Product Labeling (SPL)",
                    content=f"Official DailyMed Prescribing Label: {title}. SetID: {setid}. Published Date: {pub_date}.",
                    update_date=pub_date,
                    drug_name=clean_name,
                    is_direct_quote=True,
                ))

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
