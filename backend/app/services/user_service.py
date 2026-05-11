from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.user import User, UserRole
from app.schemas.user import UserUpdate
from typing import List, Optional

def get_all_doctors(db: Session) -> List[User]:
    return db.query(User).filter(User.role == UserRole.doctor, User.is_active == True).all()

def get_all_users(db: Session) -> List[User]:
    return db.query(User).filter(User.is_active == True).all()

def get_user_by_id(db: Session, user_id: int) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

def update_user(db: Session, user_id: int, update_data: UserUpdate, current_user: User) -> User:
    user = get_user_by_id(db, user_id)
    if current_user.role != UserRole.admin and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Cannot update another user's profile")
    for field, value in update_data.model_dump(exclude_none=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user

def toggle_user_active(db: Session, user_id: int) -> User:
    user = get_user_by_id(db, user_id)
    user.is_active = not user.is_active
    db.commit()
    db.refresh(user)
    return user

def get_dashboard_stats(db: Session) -> dict:
    from app.models.appointment import Appointment, AppointmentStatus
    total_patients = db.query(User).filter(User.role == UserRole.patient).count()
    total_doctors = db.query(User).filter(User.role == UserRole.doctor).count()
    total_appointments = db.query(Appointment).count()
    pending = db.query(Appointment).filter(Appointment.status == AppointmentStatus.pending).count()
    confirmed = db.query(Appointment).filter(Appointment.status == AppointmentStatus.confirmed).count()
    completed = db.query(Appointment).filter(Appointment.status == AppointmentStatus.completed).count()
    return {
        "total_patients": total_patients,
        "total_doctors": total_doctors,
        "total_appointments": total_appointments,
        "pending_appointments": pending,
        "confirmed_appointments": confirmed,
        "completed_appointments": completed,
    }
