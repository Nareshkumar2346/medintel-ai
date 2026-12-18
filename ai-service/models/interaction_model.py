from typing import Optional
from pydantic import BaseModel


class DrugInteractionRequest(BaseModel):
    drug1: str
    drug2: str
    severity: Optional[str] = ""
    interaction: Optional[str] = ""
    recommendation: Optional[str] = ""
