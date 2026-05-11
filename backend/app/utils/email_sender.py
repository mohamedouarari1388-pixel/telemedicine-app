import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import settings
import logging

logger = logging.getLogger(__name__)

def send_email(to: str, subject: str, body_html: str) -> bool:
    """Send email. Returns True on success, False on failure (non-blocking)."""
    if not settings.SMTP_USER or not settings.SMTP_PASSWORD:
        logger.info(f"[EMAIL MOCK] To: {to} | Subject: {subject}")
        return True
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = settings.SMTP_USER
        msg["To"] = to
        msg.attach(MIMEText(body_html, "html"))
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.sendmail(settings.SMTP_USER, to, msg.as_string())
        return True
    except Exception as e:
        logger.error(f"Email send failed: {e}")
        return False

def send_appointment_confirmation(patient_email: str, patient_name: str,
                                  doctor_name: str, scheduled_at: str):
    subject = "✅ Confirmation de votre rendez-vous — TéléMéd"
    body = f"""
    <div style="font-family:Arial;max-width:600px;margin:auto;">
      <div style="background:#1A5276;color:white;padding:20px;border-radius:8px 8px 0 0;">
        <h2>Rendez-vous confirmé</h2>
      </div>
      <div style="padding:20px;border:1px solid #AED6F1;border-radius:0 0 8px 8px;">
        <p>Bonjour <b>{patient_name}</b>,</p>
        <p>Votre rendez-vous avec <b>Dr. {doctor_name}</b> est confirmé pour le :</p>
        <p style="font-size:18px;color:#1A5276;font-weight:bold;">{scheduled_at}</p>
        <p>Connectez-vous sur TéléMéd pour rejoindre votre consultation vidéo.</p>
      </div>
    </div>"""
    send_email(patient_email, subject, body)

def send_reminder_notification(patient_email: str, patient_name: str, medication: str, dosage: str, time: str):
    subject = f"💊 Rappel : {medication} — TéléMéd"
    body = f"""
    <div style="font-family:Arial;max-width:600px;margin:auto;">
      <div style="background:#2E86C1;color:white;padding:20px;border-radius:8px 8px 0 0;">
        <h2>Rappel de médicament</h2>
      </div>
      <div style="padding:20px;border:1px solid #AED6F1;">
        <p>Bonjour <b>{patient_name}</b>,</p>
        <p>Pensez à prendre votre médicament :</p>
        <div style="background:#D6EAF8;padding:15px;border-radius:8px;margin:15px 0;">
          <p><b>💊 {medication}</b> — {dosage}</p>
          <p>Heure : <b>{time}</b></p>
        </div>
      </div>
    </div>"""
    send_email(patient_email, subject, body)
