from typing import Optional
from pydantic import BaseModel


class DrugRequest(BaseModel):
    drugName: str
    genericName: str = ""
    manufacturer: Optional[str] = ""
    category: Optional[str] = ""
    dosage: Optional[str] = ""
    description: Optional[str] = ""
    sideEffects: Optional[str] = ""
    precautions: Optional[str] = ""
