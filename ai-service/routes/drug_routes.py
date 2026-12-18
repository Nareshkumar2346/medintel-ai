from fastapi import APIRouter, HTTPException
from models.drug_request import DrugRequest
from services.drug_service import explain_drug

router = APIRouter()


@router.post("/drug/explain")
@router.post("/api/ai/drug-explanation")
def explain(drug: DrugRequest):
    try:
        explanation = explain_drug(drug)
        return {
            "success": True,
            "summary": f"Safety & usage guide for {drug.drugName} ({drug.genericName})",
            "explanation": explanation,
            "warnings": [
                "This AI information is for educational purposes only and does not replace medical advice from a qualified healthcare professional."
            ],
            "precautions": [drug.precautions] if drug.precautions else [],
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Gemini AI service error: {str(e)}",
            "explanation": "Unable to generate AI explanation at this time. Please consult your physician or pharmacist."
        }
