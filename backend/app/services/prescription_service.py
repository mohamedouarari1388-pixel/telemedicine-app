from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.prescription import Prescription
from app.models.user import User, UserRole
from app.schemas.prescription import PrescriptionCreate
from app.utils.pdf_generator import generate_prescription_pdf
from typing import List
from datetime import datetime, timedelta

def _enrich(p: Prescription) -> dict:
    d = {c.name: getattr(p, c.name) for c in p.__table__.columns}
    d["patient_name"] = p.patient.full_name if p.patient else None
    d["doctor_name"] = p.doctor.full_name if p.doctor else None
    return d

def create_prescription(db: Session, data: PrescriptionCreate, doctor: User) -> dict:
    patient = db.query(User).filter(User.id == data.patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    valid_until = data.valid_until or (datetime.utcnow() + timedelta(days=90))
    meds_list = [m.model_dump() for m in data.medications]

    prescription = Prescription(
        patient_id=data.patient_id,
        doctor_id=doctor.id,
        appointment_id=data.appointment_id,
        medications=meds_list,
        diagnosis=data.diagnosis,
        instructions=data.instructions,
        valid_until=valid_until,
        is_signed=True,
    )
    db.add(prescription)
    db.commit()
    db.refresh(prescription)

    # Generate PDF
    try:
        pdf_data = {
            "id": prescription.id,
            "doctor_name": doctor.full_name,
            "doctor_speciality": doctor.speciality or "Médecin",
            "patient_name": patient.full_name,
            "diagnosis": data.diagnosis,
            "medications": meds_list,
            "instructions": data.instructions,
            "valid_until": valid_until.strftime("%d/%m/%Y"),
        }
        filename = generate_prescription_pdf(pdf_data)
        prescription.pdf_path = filename
        db.commit()
        db.refresh(prescription)
    except Exception as e:
        print(f"PDF generation warning: {e}")

    return _enrich(prescription)

def get_prescriptions(db: Session, user: User) -> List[dict]:
    if user.role == UserRole.patient:
        prescriptions = db.query(Prescription).filter(Prescription.patient_id == user.id).order_by(Prescription.created_at.desc()).all()
    elif user.role == UserRole.doctor:
        prescriptions = db.query(Prescription).filter(Prescription.doctor_id == user.id).order_by(Prescription.created_at.desc()).all()
    else:
        prescriptions = db.query(Prescription).order_by(Prescription.created_at.desc()).all()
    return [_enrich(p) for p in prescriptions]

def get_prescription_by_id(db: Session, prescription_id: int, current_user: User) -> dict:
    p = db.query(Prescription).filter(Prescription.id == prescription_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Prescription not found")
    if current_user.role not in (UserRole.admin,) and p.patient_id != current_user.id and p.doctor_id != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")
    return _enrich(p)
