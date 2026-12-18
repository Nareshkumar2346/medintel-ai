from typing import Optional, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from models.interaction_model import DrugInteractionRequest
from services.interaction_service import explain_interaction
from services.retrieval.evidence_retriever import MedicalEvidenceRetriever

router = APIRouter(
    tags=["Drug Interaction"]
)

retriever = MedicalEvidenceRetriever()


class InteractionEvidenceRequest(BaseModel):
    drug1: Optional[str] = None
    drug2: Optional[str] = None
    drugs: Optional[List[str]] = None


@router.post("/interaction/")
@router.post("/interaction")
@router.post("/api/ai/interaction")
def interaction(request: DrugInteractionRequest):
    try:
        explanation = explain_interaction(request)
        return {
            "success": True,
            "explanation": explanation
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"AI interaction service error: {str(e)}",
            "explanation": "Unable to generate interaction explanation. Please consult a doctor before combining medications."
        }


@router.post("/interaction/evidence")
@router.post("/api/ai/interaction/evidence")
def interaction_evidence(request: InteractionEvidenceRequest):
    drug_list = []
    if request.drugs:
        drug_list = [d.strip() for d in request.drugs if d and d.strip()]
    else:
        if request.drug1 and request.drug1.strip():
            drug_list.append(request.drug1.strip())
        if request.drug2 and request.drug2.strip():
            drug_list.append(request.drug2.strip())

    if len(drug_list) < 2:
        raise HTTPException(status_code=400, detail="At least two medications must be specified for an interaction evidence evaluation.")

    query_str = " and ".join(drug_list)
    bundle = retriever.retrieve_evidence_for_query(
        query=query_str,
        explicit_drugs=drug_list
    )

    return bundle.model_dump()
