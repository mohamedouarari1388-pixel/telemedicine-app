from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.medical_record import (
    MedicalRecordCreate, MedicalRecordUpdate, MedicalRecordResponse,
    ReminderCreate, ReminderResponse
)
from app.services.medical_record_service import (
    create_record, get_patient_records, update_record,
    create_reminder, get_patient_reminders, delete_reminder
)
from app.utils.dependencies import get_current_user, require_doctor
from app.models.user import User

router = APIRouter(prefix="/api/medical-records", tags=["Medical Records"])

@router.post("/", status_code=201)
def add_record(data: MedicalRecordCreate, db: Session = Depends(get_db), doctor: User = Depends(require_doctor)):
    return create_record(db, data, doctor.id)

@router.get("/patient/{patient_id}")
def patient_records(patient_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_patient_records(db, patient_id, current_user)

@router.put("/{record_id}")
def update_record_route(record_id: int, data: MedicalRecordUpdate, db: Session = Depends(get_db), current_user: User = Depends(require_doctor)):
    return update_record(db, record_id, data, current_user)

# Reminders
@router.post("/reminders", status_code=201, response_model=ReminderResponse)
def add_reminder(data: ReminderCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return create_reminder(db, data, current_user.id)

@router.get("/reminders/me", response_model=List[ReminderResponse])
def my_reminders(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_patient_reminders(db, current_user.id)

@router.delete("/reminders/{reminder_id}", status_code=204)
def remove_reminder(reminder_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    delete_reminder(db, reminder_id, current_user.id)
