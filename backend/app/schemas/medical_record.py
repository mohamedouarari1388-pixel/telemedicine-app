from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class MedicalRecordCreate(BaseModel):
    patient_id: int
    appointment_id: Optional[int] = None
    diagnosis: Optional[str] = None
    symptoms: Optional[str] = None
    treatment: Optional[str] = None
    notes: Optional[str] = None
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None
    weight: Optional[str] = None
    temperature: Optional[str] = None
    allergies: Optional[str] = None
    chronic_conditions: Optional[str] = None

class MedicalRecordUpdate(BaseModel):
    diagnosis: Optional[str] = None
    symptoms: Optional[str] = None
    treatment: Optional[str] = None
    notes: Optional[str] = None
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None
    weight: Optional[str] = None
    temperature: Optional[str] = None

class MedicalRecordResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_id: Optional[int] = None
    diagnosis: Optional[str] = None
    symptoms: Optional[str] = None
    treatment: Optional[str] = None
    notes: Optional[str] = None
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None
    weight: Optional[str] = None
    temperature: Optional[str] = None
    allergies: Optional[str] = None
    chronic_conditions: Optional[str] = None
    created_at: datetime
    doctor_name: Optional[str] = None

    class Config:
        from_attributes = True

class ReminderCreate(BaseModel):
    medication_name: str
    dosage: str
    frequency: str
    times: List[str]
    start_date: datetime
    end_date: Optional[datetime] = None
    notes: Optional[str] = None

class ReminderResponse(BaseModel):
    id: int
    patient_id: int
    medication_name: str
    dosage: str
    frequency: str
    times: List[str]
    start_date: datetime
    end_date: Optional[datetime] = None
    notes: Optional[str] = None
    is_active: str
    created_at: datetime

    class Config:
        from_attributes = True
