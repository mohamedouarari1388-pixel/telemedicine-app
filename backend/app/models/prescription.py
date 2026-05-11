from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, JSON, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Prescription(Base):
    __tablename__ = "prescriptions"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    appointment_id = Column(Integer, ForeignKey("appointments.id"), nullable=True)

    medications = Column(JSON, nullable=False)  # list of {name, dosage, frequency, duration, instructions}
    diagnosis = Column(Text, nullable=True)
    instructions = Column(Text, nullable=True)
    is_signed = Column(Boolean, default=True)
    pdf_path = Column(String, nullable=True)
    qr_code = Column(Text, nullable=True)

    valid_until = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    patient = relationship("User", foreign_keys=[patient_id], back_populates="prescriptions_received")
    doctor = relationship("User", foreign_keys=[doctor_id], back_populates="prescriptions_written")
    appointment = relationship("Appointment")
