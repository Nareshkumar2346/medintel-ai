import logging
from typing import Dict, Any, List, Optional
from datetime import datetime, timezone

from .retrieval.evidence_models import (
    EvidenceBundle,
    EvidenceStatus,
    GroundedMedicationResponse,
)
from .retrieval.evidence_retriever import MedicalEvidenceRetriever
from .ai_service import ask_ai, get_provider

logger = logging.getLogger("grounded_chat_service")

# Global retriever instance
retriever_instance = MedicalEvidenceRetriever()


def process_grounded_query(
    query: str,
    explicit_drugs: Optional[List[str]] = None,
    conversation_id: str = "default",
    verified_db_context: str = ""
) -> GroundedMedicationResponse:
    """
    Executes the complete evidence-grounded AI pipeline:
    User Question -> Drug Identification -> Online Retrieval -> Evidence Validation -> AI Explanation -> Structured Citations.
    """
    clean_query = query.strip()
    timestamp = datetime.now(timezone.utc).isoformat()

    # Step 1-4: Retrieve and validate external evidence (DO NOT CALL AI MODEL YET)
    bundle: EvidenceBundle = retriever_instance.retrieve_evidence_for_query(
        query=clean_query,
        explicit_drugs=explicit_drugs
    )

    # Convert sources to frontend citation dictionary list
    source_citations: List[Dict[str, Any]] = []
    for item in bundle.evidence_items:
        source_citations.append({
            "source": item.source_name,
            "source_type": item.source_type.value,
            "url": item.source_url,
            "section": item.section,
            "update_date": item.update_date or "Current Published Label",
            "snippet": item.content[:300] + ("..." if len(item.content) > 300 else ""),
        })

    # Deduplicate citations by URL and section
    unique_citations = []
    seen_urls = set()
    for sc in source_citations:
        key = (sc["url"], sc["section"])
        if key not in seen_urls:
            seen_urls.add(key)
            unique_citations.append(sc)

    # Extract bulleted findings and warnings
    findings: List[str] = []
    warnings: List[str] = []

    for item in bundle.evidence_items:
        if "boxed warning" in item.section.lower():
            warnings.append(f"FDA Boxed Warning: {item.content[:250]}...")
        elif "contraindication" in item.section.lower():
            warnings.append(f"Contraindication: {item.content[:250]}...")
        elif "interaction" in item.section.lower():
            findings.append(f"Drug Interaction ({item.source_name}): {item.content[:250]}...")
        elif "patient" in item.section.lower():
            findings.append(f"Patient Guidance ({item.source_name}): {item.content[:250]}...")

    # Handle cases where LLM call is NOT needed or cannot be made
    if bundle.status_state == EvidenceStatus.DRUG_IDENTITY_AMBIGUOUS:
        msg = (
            f"The medication referenced in your query is ambiguous and may correspond to multiple active substances: "
            f"{', '.join(bundle.candidate_drugs)}. To ensure accurate safety evaluation, please specify the exact active ingredient or brand name."
        )
        return GroundedMedicationResponse(
            success=False,
            query=clean_query,
            identified_drugs=[],
            status_state=bundle.status_state,
            answer=msg,
            findings=[],
            warnings=[],
            limitations=bundle.limitations,
            sources=[],
            sources_consulted=bundle.sources_consulted,
            retrieved_at=timestamp,
        )

    if bundle.status_state == EvidenceStatus.DRUG_NOT_RECOGNIZED:
        msg = (
            "MedIntel AI was unable to identify a recognized pharmaceutical medication or active ingredient in your inquiry. "
            "Please check the spelling or provide the generic or brand name of the medication."
        )
        return GroundedMedicationResponse(
            success=False,
            query=clean_query,
            identified_drugs=[],
            status_state=bundle.status_state,
            answer=msg,
            findings=[],
            warnings=[],
            limitations=bundle.limitations,
            sources=[],
            sources_consulted=bundle.sources_consulted,
            retrieved_at=timestamp,
        )

    if bundle.status_state == EvidenceStatus.SOURCE_UNAVAILABLE:
        msg = (
            "The external medical labeling services (openFDA / DailyMed / MedlinePlus) are currently unreachable. "
            "MedIntel AI adheres to strict evidence-grounding and will not synthesize answers without verified source data. "
            "Please check your internet connection or retry momentarily."
        )
        return GroundedMedicationResponse(
            success=False,
            query=clean_query,
            identified_drugs=bundle.identified_drugs,
            status_state=bundle.status_state,
            answer=msg,
            findings=[],
            warnings=[],
            limitations=bundle.limitations,
            sources=[],
            sources_consulted=bundle.sources_consulted,
            retrieved_at=timestamp,
        )

    if bundle.status_state == EvidenceStatus.NO_RELEVANT_EVIDENCE_FOUND:
        drug_names = " and ".join(bundle.identified_drugs)
        msg = (
            f"No specific interaction, boxed warning, or labeling record was identified for {drug_names} in the queried "
            f"official sources (FDA Structured Drug Labeling, DailyMed SPL, MedlinePlus Connect).\n\n"
            f"⚠️ IMPORTANT CLINICAL LIMITATION: The absence of a documented interaction in online labeling does NOT prove that "
            f"these medications are safe to combine or free of risk. Always verify with a prescribing physician or pharmacist."
        )
        return GroundedMedicationResponse(
            success=True,
            query=clean_query,
            identified_drugs=bundle.identified_drugs,
            status_state=bundle.status_state,
            answer=msg,
            findings=[],
            warnings=[],
            limitations=bundle.limitations,
            sources=[],
            sources_consulted=bundle.sources_consulted,
            retrieved_at=timestamp,
        )

    # Step 5: Grounded AI Explanation (Called ONLY AFTER evidence is retrieved and validated)
    evidence_text_blocks = []
    for idx, item in enumerate(bundle.evidence_items[:6], 1):
        evidence_text_blocks.append(
            f"Source [{idx}] ({item.source_name} - {item.section}):\n{item.content}\n"
        )
    evidence_context = "\n".join(evidence_text_blocks)

    grounded_prompt = (
        "You are MedIntel AI, an evidence-grounded medication intelligence assistant.\n"
        "INSTRUCTIONS:\n"
        "1. Answer the question STRICTLY using the official medical evidence provided below.\n"
        "2. State known warnings, contraindications, and interaction mechanisms supported by the evidence.\n"
        "3. Explicitly state when evidence is limited or if certain details are not covered in the sources.\n"
        "4. DO NOT invent dosages, prescribe treatments, or classify severity without source backing.\n"
        "5. Distinguish direct source findings from general guidance.\n\n"
        f"OFFICIAL EVIDENCE RETRIEVED:\n{evidence_context}\n\n"
    )

    if verified_db_context:
        grounded_prompt += f"INTERNAL MEDINTEL DATASET REFERENCE (POSTGRESQL):\n{verified_db_context}\n\n"

    grounded_prompt += f"USER QUESTION: {clean_query}\n\nANSWER:"

    try:
        logger.info(f"Invoking AI model for grounded explanation on {bundle.identified_drugs}...")
        ai_response_text = ask_ai(grounded_prompt)
    except Exception as e:
        logger.error(f"AI generation failed: {e}", exc_info=True)
        ai_response_text = (
            "Evidence was successfully retrieved from official FDA and NLM sources, but an error occurred during "
            "AI narrative synthesis. Please review the direct source findings and citations below."
        )

    return GroundedMedicationResponse(
        success=True,
        query=clean_query,
        identified_drugs=bundle.identified_drugs,
        status_state=bundle.status_state,
        answer=ai_response_text,
        findings=findings[:6],
        warnings=warnings[:4],
        limitations=bundle.limitations,
        sources=unique_citations[:6],
        sources_consulted=bundle.sources_consulted,
        retrieved_at=timestamp,
    )
