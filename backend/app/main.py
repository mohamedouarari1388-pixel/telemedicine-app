from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
from apscheduler.schedulers.background import BackgroundScheduler
import os, time, logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DEMO_USERS = [
    ("admin@telemed.ma",     "Administrateur TéléMéd", "Admin@1234",   "admin",   None),
    ("dr.benali@telemed.ma", "Dr. Karim Benali",        "Doctor@1234",  "doctor",  "Médecine générale"),
    ("dr.amrani@telemed.ma", "Dr. Fatima Amrani",       "Doctor@1234",  "doctor",  "Cardiologie"),
    ("dr.raji@telemed.ma",   "Dr. Hassan Raji",         "Doctor@1234",  "doctor",  "Dermatologie"),
    ("patient@telemed.ma",   "Mohammed El Fassi",       "Patient@1234", "patient", None),
    ("sara@telemed.ma",      "Sara Tahiri",             "Patient@1234", "patient", None),
]

def init_db():
    """Create tables then seed demo users."""
    from app.database import create_tables, SessionLocal
    from app.models.user import User, UserRole
    from app.utils.password import hash_password

    create_tables()
    logger.info("✅ Tables ready")

    db = SessionLocal()
    try:
        for email, name, pwd, role, spec in DEMO_USERS:
            if not db.query(User).filter(User.email == email).first():
                db.add(User(
                    email=email, full_name=name,
                    hashed_password=hash_password(pwd),
                    role=UserRole(role), speciality=spec,
                    is_active=True, is_verified=True,
                ))
        db.commit()
        logger.info("✅ Demo users seeded")
    except Exception as e:
        db.rollback()
        logger.error(f"Seed error: {e}")
    finally:
        db.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 TéléMéd starting...")
    # Retry DB init (postgres may not be ready immediately)
    for attempt in range(20):
        try:
            init_db()
            break
        except Exception as e:
            logger.warning(f"DB init attempt {attempt+1}/20: {e}")
            time.sleep(3)

    scheduler = BackgroundScheduler()
    def run_reminders():
        from app.database import SessionLocal
        from app.services.notification_service import check_and_send_reminders
        db = SessionLocal()
        try:
            check_and_send_reminders(db)
        finally:
            db.close()
    scheduler.add_job(run_reminders, "interval", minutes=1)
    scheduler.start()
    yield
    scheduler.shutdown()
    logger.info("👋 TéléMéd stopped")

def create_app() -> FastAPI:
    app = FastAPI(title="TéléMéd API", version="1.0.0", lifespan=lifespan)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    os.makedirs("/app/prescriptions", exist_ok=True)
    app.mount("/prescriptions", StaticFiles(directory="/app/prescriptions"), name="prescriptions")

    from app.routes import auth, users, appointments, medical_records, prescriptions, video
    app.include_router(auth.router)
    app.include_router(users.router)
    app.include_router(appointments.router)
    app.include_router(medical_records.router)
    app.include_router(prescriptions.router)
    app.include_router(video.router)

    @app.get("/")
    def root():
        return {"message": "TéléMéd API v1.0", "docs": "/docs"}

    @app.get("/health")
    def health():
        return {"status": "healthy"}

    return app

app = create_app()
