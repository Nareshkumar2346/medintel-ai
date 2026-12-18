import re
import logging
import urllib.parse
from typing import List, Tuple, Dict, Any, Optional
from .base_client import execute_http_get, RetrievalException

logger = logging.getLogger("drug_identifier")

RXNAV_BASE_URL = "https://rxnav.nlm.nih.gov/REST"
SOURCE_NAME = "National Library of Medicine (RxNav / RxNorm)"

# Standard regex to extract potential drug names from natural questions
COMMON_STOP_WORDS = {
    "what", "is", "the", "are", "can", "i", "take", "with", "and", "or", "interaction",
    "interactions", "between", "effects", "side", "of", "dosage", "warnings", "warning",
    "boxed", "black", "box", "precautions", "precaution", "contraindications",
    "contraindication", "for", "in", "safe", "safety", "doctor", "prescribed", "prescribe",
    "taking", "use", "used", "using", "should", "how", "much", "does", "have", "tell",
    "me", "about", "information", "info", "advice", "guideline", "guidelines", "risks",
    "risk", "details", "allergies", "symptoms", "symptom", "reaction", "reactions",
    "adverse", "patient", "patients", "dose", "doses", "pill", "pills", "tablet",
    "tablets", "capsule", "capsules", "injection", "daily", "mg", "ml", "medication",
    "medications", "medicine", "medicines", "drug", "drugs", "check", "vs", "versus",
    "food", "alcohol", "pregnancy", "breastfeeding", "child", "children", "adult",
    "adults", "indication", "indications", "label", "labeling", "labels", "overdose"
}


class DrugIdentifier:

    def __init__(self, rxnav_url: str = RXNAV_BASE_URL, timeout: float = 5.0):
        self.rxnav_url = rxnav_url
        self.timeout = timeout

    def identify_drugs_from_text(self, text: str) -> Tuple[List[str], bool, List[str]]:
        """
        Extracts drug names, checks for ambiguity, and returns:
        (recognized_drugs, is_ambiguous, candidate_options)
        """
        clean_text = text.strip()
        if not clean_text:
            return [], False, []

        # 1. Check for standard separators: "and", "&", "with", ",", "+"
        # e.g. "Aspirin and Warfarin", "Lisinopril + Ibuprofen"
        multi_parts = re.split(r"\s+(?:and|with|\+|vs|versus)\s+|,\s*", clean_text, flags=re.IGNORECASE)
        potential_names = []

        if len(multi_parts) >= 2:
            for part in multi_parts:
                p = part.strip()
                # Remove question phrasing from edges
                p = re.sub(r"^(?:can i take|what is|how about|check)\s+", "", p, flags=re.IGNORECASE).strip()
                p = re.sub(r"[?!.,;]+$", "", p).strip()
                if p and p.lower() not in COMMON_STOP_WORDS and len(p) >= 2:
                    potential_names.append(p)
        else:
            # Tokenize or extract capitalized/medical terms
            tokens = re.findall(r"\b[A-Za-z0-9\-]+\b", clean_text)
            for token in tokens:
                if token.lower() not in COMMON_STOP_WORDS and len(token) >= 3:
                    potential_names.append(token)

        if not potential_names:
            return [], False, []

        verified_drugs: List[str] = []
        candidates: List[str] = []

        for name in potential_names:
            norm_name, ambig, cand = self.verify_and_disambiguate(name)
            if ambig:
                candidates.extend(cand)
            elif norm_name:
                if norm_name not in verified_drugs:
                    verified_drugs.append(norm_name)

        is_ambiguous = bool(candidates and not verified_drugs)
        return verified_drugs, is_ambiguous, list(dict.fromkeys(candidates))

    def verify_and_disambiguate(self, term: str) -> Tuple[Optional[str], bool, List[str]]:
        """
        Queries RxNav approximateTerm and rxcui to resolve standardized drug name.
        Returns: (standardized_name, is_ambiguous, candidate_list)
        """
        clean_term = term.strip()
        encoded = urllib.parse.quote(clean_term)

        # First, try direct RxCUI match
        rxcui_url = f"{self.rxnav_url}/rxcui.json?name={encoded}"
        try:
            status_code, data, _ = execute_http_get(
                url=rxcui_url,
                source_name=SOURCE_NAME,
                timeout=self.timeout
            )
            rx_ids = data.get("idGroup", {}).get("rxnormId", [])
            if rx_ids:
                return clean_term.capitalize(), False, []
        except Exception as e:
            logger.debug(f"Direct RxCUI check failed for '{term}': {e}")

        # Second, try approximateTerm
        approx_url = f"{self.rxnav_url}/approximateTerm.json?term={encoded}&maxEntries=4"
        try:
            status_code, data, _ = execute_http_get(
                url=approx_url,
                source_name=SOURCE_NAME,
                timeout=self.timeout
            )
            candidates = data.get("approximateGroup", {}).get("candidate", [])
            if not candidates:
                return None, False, []

            # Check candidate names
            distinct_names = []
            for c in candidates:
                c_name = c.get("name")
                if c_name and c_name.lower() not in [d.lower() for d in distinct_names]:
                    distinct_names.append(c_name)

            if len(distinct_names) > 1 and float(candidates[0].get("score", 0)) < 15:
                # Top candidates are close in score -> Ambiguous identity
                return None, True, distinct_names[:4]

            if distinct_names:
                return distinct_names[0], False, []

            return None, False, []

        except Exception as e:
            logger.warning(f"RxNav approximateTerm error for '{term}': {e}")
            # Fallback: if alphabetic and reasonable length, return capitalized term
            if clean_term.isalpha() and len(clean_term) >= 3:
                return clean_term.capitalize(), False, []
            return None, False, []
