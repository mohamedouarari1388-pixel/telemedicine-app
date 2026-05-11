from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SAEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

class UserRole(str, enum.Enum):
    patient = "patient"
    doctor = "doctor"
    admin = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(SAEnum(UserRole), default=UserRole.patient, nullable=False)
    phone = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Doctor-specific
    speciality = Column(String, nullable=True)
    license_number = Column(String, nullable=True)
    bio = Column(String, nullable=True)

    # Relationships
    appointments_as_patient = relationship("Appointment", foreign_keys="Appointment.patient_id", back_populates="patient")
    appointments_as_doctor = relationship("Appointment", foreign_keys="Appointment.doctor_id", back_populates="doctor")
    medical_records = relationship("MedicalRecord", foreign_keys="MedicalRecord.patient_id", back_populates="patient")
    prescriptions_written = relationship("Prescription", foreign_keys="Prescription.doctor_id", back_populates="doctor")
    prescriptions_received = relationship("Prescription", foreign_keys="Prescription.patient_id", back_populates="patient")
    reminders = relationship("MedicationReminder", back_populates="patient")
