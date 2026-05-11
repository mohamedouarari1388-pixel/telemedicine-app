from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.medical_record import MedicalRecord, MedicationReminder
from app.models.user import User, UserRole
from app.schemas.medical_record import MedicalRecordCreate, MedicalRecordUpdate, ReminderCreate
from typing import List

def _enrich_record(rec: MedicalRecord) -> dict:
    d = {c.name: getattr(rec, c.name) for c in rec.__table__.columns}
    d["doctor_name"] = rec.doctor.full_name if rec.doctor else None
    return d

def create_record(db: Session, data: MedicalRecordCreate, doctor_id: int) -> dict:
    patient = db.query(User).filter(User.id == data.patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    rec = MedicalRecord(**data.model_dump(), doctor_id=doctor_id)
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return _enrich_record(rec)

def get_patient_records(db: Session, patient_id: int, current_user: User) -> List[dict]:
    if current_user.role == UserRole.patient and current_user.id != patient_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    recs = db.query(MedicalRecord).filter(MedicalRecord.patient_id == patient_id).order_by(MedicalRecord.created_at.desc()).all()
    return [_enrich_record(r) for r in recs]

def update_record(db: Session, record_id: int, data: MedicalRecordUpdate, current_user: User) -> dict:
    rec = db.query(MedicalRecord).filter(MedicalRecord.id == record_id).first()
    if not rec:
        raise HTTPException(status_code=404, detail="Record not found")
    if current_user.role not in (UserRole.doctor, UserRole.admin) and rec.doctor_id != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(rec, field, value)
    db.commit()
    db.refresh(rec)
    return _enrich_record(rec)

# Reminders
def create_reminder(db: Session, data: ReminderCreate, patient_id: int) -> MedicationReminder:
    reminder = MedicationReminder(**data.model_dump(), patient_id=patient_id)
    db.add(reminder)
    db.commit()
    db.refresh(reminder)
    return reminder

def get_patient_reminders(db: Session, patient_id: int) -> List[MedicationReminder]:
    return db.query(MedicationReminder).filter(
        MedicationReminder.patient_id == patient_id,
        MedicationReminder.is_active == "true"
    ).order_by(MedicationReminder.created_at.desc()).all()

def delete_reminder(db: Session, reminder_id: int, patient_id: int):
    reminder = db.query(MedicationReminder).filter(MedicationReminder.id == reminder_id).first()
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    if reminder.patient_id != patient_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    reminder.is_active = "false"
    db.commit()
