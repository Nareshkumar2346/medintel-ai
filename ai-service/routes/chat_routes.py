import logging
from typing import Optional, List, Dict, Any
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.grounded_chat_service import process_grounded_query
from services.retrieval.evidence_retriever import MedicalEvidenceRetriever
from services.chat_service import reset_conversation_history

logger = logging.getLogger("chat_routes")
router = APIRouter(tags=["Medication Safety Chatbot"])

retriever_direct = MedicalEvidenceRetriever()


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = "default"
    verified_context: Optional[str] = ""
    sources: Optional[List[Dict[str, Any]]] = None
    explicit_drugs: Optional[List[str]] = None


class EvidenceRequest(BaseModel):
    query: str
    explicit_drugs: Optional[List[str]] = None


class ResetRequest(BaseModel):
    conversation_id: Optional[str] = "default"


@router.post("/chat")
@router.post("/api/ai/chat")
def chat(request: ChatRequest):
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    try:
        response = process_grounded_query(
            query=request.message.strip(),
            explicit_drugs=request.explicit_drugs,
            conversation_id=request.conversation_id or "default",
            verified_db_context=request.verified_context or ""
        )

        return {
            "success": response.success,
            "provider": "local",
            "model": "Qwen2.5-3B-Instruct (Grounded)",
            "status": response.status_state.value,
            "message": response.answer,
            "answer": response.answer,
            "identified_drugs": response.identified_drugs,
            "findings": response.findings,
            "warnings": response.warnings,
            "limitations": response.limitations,
            "sources": response.sources,
            "sources_consulted": [s.model_dump() for s in response.sources_consulted],
            "retrieved_at": response.retrieved_at,
            "conversation_id": request.conversation_id or "default",
            "disclaimer": response.disclaimer,
        }
    except Exception as e:
        logger.error(f"Grounded chat route error: {e}", exc_info=True)
        return {
            "success": False,
            "provider": "local",
            "status": "SOURCE_UNAVAILABLE",
            "message": f"MedIntel AI Service Error: {str(e)}",
            "answer": f"MedIntel AI Service Error: {str(e)}",
            "findings": [],
            "warnings": [],
            "limitations": "Service error occurred during evidence retrieval or generation.",
            "sources": [],
            "sources_consulted": [],
            "disclaimer": "AI-generated educational information. Consult a qualified healthcare professional for medical advice.",
        }


@router.post("/evidence")
@router.post("/api/ai/evidence")
def get_evidence(request: EvidenceRequest):
    if not request.query or not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty.")

    try:
        bundle = retriever_direct.retrieve_evidence_for_query(
            query=request.query.strip(),
            explicit_drugs=request.explicit_drugs
        )
        return bundle.model_dump()
    except Exception as e:
        logger.error(f"Evidence endpoint error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/chat/reset")
@router.post("/api/ai/chat/reset")
def reset_chat(request: ResetRequest):
    cid = request.conversation_id or "default"
    reset_conversation_history(cid)
    return {
        "success": True,
        "message": f"Conversation history cleared for session '{cid}'."
    }
