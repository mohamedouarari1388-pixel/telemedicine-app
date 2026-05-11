from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.user import UserResponse, UserUpdate, DoctorPublic
from app.services.user_service import (
    get_all_doctors, get_all_users, get_user_by_id,
    update_user, toggle_user_active, get_dashboard_stats
)
from app.utils.dependencies import get_current_user, require_admin
from app.models.user import User

router = APIRouter(prefix="/api/users", tags=["Users"])

@router.get("/doctors", response_model=List[DoctorPublic])
def list_doctors(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    return get_all_doctors(db)

@router.get("/", response_model=List[UserResponse])
def list_users(db: Session = Depends(get_db), _: User = Depends(require_admin)):
    return get_all_users(db)

@router.get("/stats")
def dashboard_stats(db: Session = Depends(get_db), _: User = Depends(require_admin)):
    return get_dashboard_stats(db)

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_user_by_id(db, user_id)

@router.put("/{user_id}", response_model=UserResponse)
def update_user_profile(user_id: int, data: UserUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return update_user(db, user_id, data, current_user)

@router.post("/{user_id}/toggle-active", response_model=UserResponse)
def toggle_active(user_id: int, db: Session = Depends(get_db), _: User = Depends(require_admin)):
    return toggle_user_active(db, user_id)
