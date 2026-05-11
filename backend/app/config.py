from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql://teleuser:telepass@db:5432/telemedecine"

    # JWT
    SECRET_KEY: str = "super-secret-key-change-in-production-2024"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24h

    # App
    APP_NAME: str = "TéléMéd Platform"
    DEBUG: bool = True
    FRONTEND_URL: str = "http://localhost:5173"

    # Email (optional)
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""

    # Jitsi
    JITSI_DOMAIN: str = "meet.jit.si"

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()
