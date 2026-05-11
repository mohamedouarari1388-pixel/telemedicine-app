from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.appointment import AppointmentCreate, AppointmentUpdate, AppointmentResponse
from app.services.appointment_service import (
    create_appointment, get_appointments_for_user,
    update_appointment, cancel_appointment, complete_appointment
)
from app.utils.dependencies import get_current_user, require_doctor
from app.models.user import User

router = APIRouter(prefix="/api/appointments", tags=["Appointments"])

@router.post("/", status_code=201)
def book_appointment(data: AppointmentCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return create_appointment(db, data, current_user.id)

@router.get("/")
def list_appointments(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_appointments_for_user(db, current_user)

@router.put("/{appt_id}")
def update_appt(appt_id: int, data: AppointmentUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return update_appointment(db, appt_id, data, current_user)

@router.post("/{appt_id}/cancel")
def cancel_appt(appt_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return cancel_appointment(db, appt_id, current_user)

@router.post("/{appt_id}/complete")
def complete_appt(appt_id: int, db: Session = Depends(get_db), doctor: User = Depends(require_doctor)):
    return complete_appointment(db, appt_id)
