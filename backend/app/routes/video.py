from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.video_service import get_room_config
from app.models.appointment import Appointment
from app.models.user import User
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/api/video", tags=["Video"])

@router.get("/room/{appointment_id}")
def get_room(appointment_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    appt = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    if current_user.id not in (appt.patient_id, appt.doctor_id):
        raise HTTPException(status_code=403, detail="Not a participant of this appointment")
    config = get_room_config(appt.video_room_id, current_user.full_name, current_user.role)
    return config
