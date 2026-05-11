from sqlalchemy import create_engine, event
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    from app.models.user import User                              # noqa
    from app.models.appointment import Appointment               # noqa
    from app.models.medical_record import MedicalRecord, MedicationReminder  # noqa
    from app.models.prescription import Prescription             # noqa
    Base.metadata.create_all(bind=engine)
