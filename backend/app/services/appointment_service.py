from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.appointment import Appointment, AppointmentStatus
from app.models.user import User, UserRole
from app.schemas.appointment import AppointmentCreate, AppointmentUpdate, AppointmentResponse
from typing import List
import uuid

def _enrich(appt: Appointment) -> dict:
    d = {c.name: getattr(appt, c.name) for c in appt.__table__.columns}
    d["patient_name"] = appt.patient.full_name if appt.patient else None
    d["doctor_name"] = appt.doctor.full_name if appt.doctor else None
    return d

def create_appointment(db: Session, data: AppointmentCreate, patient_id: int) -> dict:
    doctor = db.query(User).filter(User.id == data.doctor_id, User.role == UserRole.doctor).first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    room_id = f"telemed-{uuid.uuid4().hex[:12]}"
    appt = Appointment(
        patient_id=patient_id,
        doctor_id=data.doctor_id,
        scheduled_at=data.scheduled_at,
        duration_minutes=data.duration_minutes,
        appointment_type=data.appointment_type,
        reason=data.reason,
        video_room_id=room_id,
        status=AppointmentStatus.confirmed,
    )
    db.add(appt)
    db.commit()
    db.refresh(appt)
    return _enrich(appt)

def get_appointments_for_user(db: Session, user: User) -> List[dict]:
    if user.role == UserRole.patient:
        appts = db.query(Appointment).filter(Appointment.patient_id == user.id).order_by(Appointment.scheduled_at.desc()).all()
    elif user.role == UserRole.doctor:
        appts = db.query(Appointment).filter(Appointment.doctor_id == user.id).order_by(Appointment.scheduled_at.desc()).all()
    else:
        appts = db.query(Appointment).order_by(Appointment.scheduled_at.desc()).all()
    return [_enrich(a) for a in appts]

def update_appointment(db: Session, appt_id: int, data: AppointmentUpdate, current_user: User) -> dict:
    appt = db.query(Appointment).filter(Appointment.id == appt_id).first()
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    if current_user.role not in (UserRole.admin, UserRole.doctor) and appt.patient_id != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(appt, field, value)
    db.commit()
    db.refresh(appt)
    return _enrich(appt)

def cancel_appointment(db: Session, appt_id: int, current_user: User) -> dict:
    appt = db.query(Appointment).filter(Appointment.id == appt_id).first()
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    if current_user.role != UserRole.admin and appt.patient_id != current_user.id and appt.doctor_id != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")
    appt.status = AppointmentStatus.cancelled
    db.commit()
    db.refresh(appt)
    return _enrich(appt)

def complete_appointment(db: Session, appt_id: int) -> dict:
    appt = db.query(Appointment).filter(Appointment.id == appt_id).first()
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    appt.status = AppointmentStatus.completed
    db.commit()
    db.refresh(appt)
    return _enrich(appt)
