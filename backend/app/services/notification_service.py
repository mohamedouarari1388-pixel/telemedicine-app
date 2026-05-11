from sqlalchemy.orm import Session
from app.models.medical_record import MedicationReminder
from app.models.user import User
from app.utils.email_sender import send_reminder_notification
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

def check_and_send_reminders(db: Session):
    """Check active reminders and send notifications. Called by scheduler."""
    now = datetime.now()
    current_time = now.strftime("%H:%M")
    reminders = db.query(MedicationReminder).filter(MedicationReminder.is_active == "true").all()
    sent = 0
    for reminder in reminders:
        if current_time in (reminder.times or []):
            patient = db.query(User).filter(User.id == reminder.patient_id).first()
            if patient:
                send_reminder_notification(
                    patient.email, patient.full_name,
                    reminder.medication_name, reminder.dosage, current_time
                )
                sent += 1
                logger.info(f"Reminder sent to {patient.email} for {reminder.medication_name}")
    return sent
