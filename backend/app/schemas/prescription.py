from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class MedicationItem(BaseModel):
    name: str
    dosage: str
    frequency: str
    duration: str
    instructions: Optional[str] = None

class PrescriptionCreate(BaseModel):
    patient_id: int
    appointment_id: Optional[int] = None
    medications: List[MedicationItem]
    diagnosis: Optional[str] = None
    instructions: Optional[str] = None
    valid_until: Optional[datetime] = None

class PrescriptionResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_id: Optional[int] = None
    medications: List[Dict[str, Any]]
    diagnosis: Optional[str] = None
    instructions: Optional[str] = None
    is_signed: bool
    pdf_path: Optional[str] = None
    qr_code: Optional[str] = None
    valid_until: Optional[datetime] = None
    created_at: datetime
    patient_name: Optional[str] = None
    doctor_name: Optional[str] = None

    class Config:
        from_attributes = True
