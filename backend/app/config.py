import os
from pathlib import Path
from pydantic import BaseModel
from dotenv import load_dotenv

# Load .env from backend directory if present
BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / ".env"
load_dotenv(dotenv_path=env_path)

def resolve_database_url() -> str:
    url = os.getenv("DATABASE_URL")
    if not url or url.strip() in ("sqlite:///./debt_relief.db", "sqlite:///debt_relief.db"):
        return f"sqlite:///{(BASE_DIR / 'debt_relief.db').resolve().as_posix()}"
    return url

class Settings(BaseModel):
    PROJECT_NAME: str = "AI Powered Debt Relief & Financial Recovery Platform"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    
    # Database
    DATABASE_URL: str = resolve_database_url()
    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super-secret-debt-relief-jwt-key-change-in-prod-2026")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440")) # 24 hours
    
    # Gemini AI Configuration
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    
    # CORS
    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000"
    ]

settings = Settings()
