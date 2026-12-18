from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class EvidenceStatus(str, Enum):
    EVIDENCE_FOUND = "EVIDENCE_FOUND"
    NO_RELEVANT_EVIDENCE_FOUND = "NO_RELEVANT_EVIDENCE_FOUND"
    DRUG_IDENTITY_AMBIGUOUS = "DRUG_IDENTITY_AMBIGUOUS"
    DRUG_NOT_RECOGNIZED = "DRUG_NOT_RECOGNIZED"
    SOURCE_UNAVAILABLE = "SOURCE_UNAVAILABLE"
    CONFLICTING_EVIDENCE = "CONFLICTING_EVIDENCE"


class SourceType(str, Enum):
    OFFICIAL_LABEL = "OFFICIAL_LABEL"
    PATIENT_EDUCATION = "PATIENT_EDUCATION"
    STANDARDIZED_TERMINOLOGY = "STANDARDIZED_TERMINOLOGY"
    DATABASE_REFERENCE = "DATABASE_REFERENCE"


class SourceConsultationStatus(BaseModel):
    source_name: str
    status: str  # "SUCCESS", "NO_DATA", "UNAVAILABLE", "RATE_LIMITED", "TIMEOUT"
    endpoint_used: Optional[str] = None
    response_time_ms: Optional[float] = None
    records_retrieved: int = 0
    error_message: Optional[str] = None


class EvidenceItem(BaseModel):
    source_name: str
    source_type: SourceType
    source_url: str
    section: str  # e.g., "Drug Interactions", "Boxed Warning", "Contraindications", "Patient Summary"
    content: str
    update_date: Optional[str] = None
    drug_name: Optional[str] = None
    is_direct_quote: bool = True


class EvidenceBundle(BaseModel):
    query: str
    identified_drugs: List[str] = Field(default_factory=list)
    status_state: EvidenceStatus = EvidenceStatus.NO_RELEVANT_EVIDENCE_FOUND
    candidate_drugs: List[str] = Field(default_factory=list)
    sources_consulted: List[SourceConsultationStatus] = Field(default_factory=list)
    evidence_items: List[EvidenceItem] = Field(default_factory=list)
    interaction_concerns: List[str] = Field(default_factory=list)
    source_supported_severity: Optional[str] = None
    retrieved_at: str
    is_multi_drug: bool = False
    evidence_summary: Optional[str] = None
    limitations: str
    disclaimer: str = (
        "Educational medical information grounded in official FDA drug labeling and NLM resources. "
        "Not a substitute for professional medical advice, diagnosis, or treatment."
    )


class GroundedMedicationResponse(BaseModel):
    success: bool = True
    query: str
    identified_drugs: List[str] = Field(default_factory=list)
    status_state: EvidenceStatus
    answer: str
    findings: List[str] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)
    limitations: str
    sources: List[Dict[str, Any]] = Field(default_factory=list)
    sources_consulted: List[SourceConsultationStatus] = Field(default_factory=list)
    internal_comparison: Optional[Dict[str, Any]] = None
    retrieved_at: str
    disclaimer: str = (
        "Educational medical information grounded in official FDA drug labeling and NLM resources. "
        "Not a substitute for professional medical advice, diagnosis, or treatment."
    )
