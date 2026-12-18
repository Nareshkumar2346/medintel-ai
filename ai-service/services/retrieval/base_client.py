import json
import logging
import time
import urllib.request
import urllib.error
import urllib.parse
from typing import Tuple, Optional, Dict, Any

logger = logging.getLogger("retrieval_client")

USER_AGENT = "MedIntel-AI/3.0 (Educational Medication Intelligence Assistant; openFDA/NLM compliant)"
DEFAULT_TIMEOUT_SEC = 6.0


class RetrievalException(Exception):
    def __init__(self, message: str, source_name: str, status_code: Optional[int] = None):
        super().__init__(message)
        self.source_name = source_name
        self.status_code = status_code


class SourceTimeoutException(RetrievalException):
    pass


class SourceRateLimitException(RetrievalException):
    pass


class SourceServerException(RetrievalException):
    pass


class SourceMalformedResponseException(RetrievalException):
    pass


def execute_http_get(
    url: str,
    source_name: str,
    headers: Optional[Dict[str, str]] = None,
    timeout: float = DEFAULT_TIMEOUT_SEC
) -> Tuple[int, Dict[str, Any], float]:
    """
    Executes a bounded HTTP GET request with robust error classification.
    Returns: (http_status, parsed_json_dict, elapsed_ms)
    """
    req_headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    }
    if headers:
        req_headers.update(headers)

    req = urllib.request.Request(url, headers=req_headers)
    t0 = time.perf_counter()

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw_bytes = resp.read()
            elapsed_ms = round((time.perf_counter() - t0) * 1000, 2)
            try:
                data = json.loads(raw_bytes.decode("utf-8", errors="replace"))
                return resp.status, data, elapsed_ms
            except Exception as e:
                logger.warning(f"[{source_name}] Malformed JSON response: {e}")
                raise SourceMalformedResponseException(
                    f"Malformed JSON from {source_name}: {str(e)}",
                    source_name=source_name,
                    status_code=resp.status
                )

    except urllib.error.HTTPError as e:
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 2)
        raw_error = e.read().decode("utf-8", errors="replace")

        # 404 in openFDA / DailyMed means "No matches found"
        if e.code == 404:
            try:
                err_json = json.loads(raw_error)
            except Exception:
                err_json = {"error": "Not Found", "message": "No matches found"}
            return 404, err_json, elapsed_ms

        if e.code == 429:
            logger.warning(f"[{source_name}] HTTP 429 Rate limited.")
            raise SourceRateLimitException(
                f"Rate limit exceeded on {source_name}",
                source_name=source_name,
                status_code=429
            )

        if e.code >= 500:
            logger.error(f"[{source_name}] HTTP {e.code} Server error: {raw_error[:200]}")
            raise SourceServerException(
                f"{source_name} server error (HTTP {e.code})",
                source_name=source_name,
                status_code=e.code
            )

        # Other 4xx client errors
        logger.warning(f"[{source_name}] HTTP {e.code} Client error: {raw_error[:200]}")
        raise RetrievalException(
            f"{source_name} HTTP {e.code} error",
            source_name=source_name,
            status_code=e.code
        )

    except (urllib.error.URLError, TimeoutError) as e:
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 2)
        reason = getattr(e, "reason", str(e))
        if "timed out" in str(reason).lower() or isinstance(e, TimeoutError):
            logger.warning(f"[{source_name}] Request timed out after {timeout}s.")
            raise SourceTimeoutException(
                f"{source_name} request timed out after {timeout}s",
                source_name=source_name
            )
        logger.error(f"[{source_name}] Connection failed: {reason}")
        raise RetrievalException(
            f"Failed to connect to {source_name}: {reason}",
            source_name=source_name
        )

    except RetrievalException:
        raise
    except Exception as e:
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 2)
        logger.error(f"[{source_name}] Unexpected error: {e}")
        raise RetrievalException(f"Unexpected error: {str(e)}", source_name=source_name)
