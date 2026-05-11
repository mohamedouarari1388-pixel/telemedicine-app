from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session
from typing import List
import os
from app.database import get_db
from app.schemas.prescription import PrescriptionCreate, PrescriptionResponse
from app.services.prescription_service import create_prescription, get_prescriptions, get_prescription_by_id
from app.utils.dependencies import get_current_user, require_doctor
from app.models.user import User

router = APIRouter(prefix="/api/prescriptions", tags=["Prescriptions"])

@router.post("/", status_code=201)
def write_prescription(data: PrescriptionCreate, db: Session = Depends(get_db), doctor: User = Depends(require_doctor)):
    return create_prescription(db, data, doctor)

@router.get("/")
def list_prescriptions(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_prescriptions(db, current_user)

@router.get("/{prescription_id}")
def get_prescription(prescription_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_prescription_by_id(db, prescription_id, current_user)

@router.get("/{prescription_id}/pdf")
def download_pdf(prescription_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    p = get_prescription_by_id(db, prescription_id, current_user)
    pdf_path = f"/app/prescriptions/{p['pdf_path']}"
    if not p.get("pdf_path") or not os.path.exists(pdf_path):
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="PDF not found")
    with open(pdf_path, "rb") as f:
        content = f.read()
    return Response(content=content, media_type="application/pdf",
                    headers={"Content-Disposition": f"attachment; filename=ordonnance_{prescription_id}.pdf"})
