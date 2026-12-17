import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    """Application configuration settings."""

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production-1234567890")

    if os.getenv("VERCEL"):
        INSTANCE_PATH = Path("/tmp")
    else:
        INSTANCE_PATH = BASE_DIR / "instance"
        INSTANCE_PATH.mkdir(exist_ok=True)

    db_url = os.getenv("DATABASE_URL")
    if db_url and db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)

    SQLALCHEMY_DATABASE_URI = db_url or f"sqlite:///{INSTANCE_PATH / 'test_portal.db'}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    # No insecure default: set ADMIN_PASSWORD in the deployment environment.
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")

    vercel_url = os.getenv("VERCEL_URL")
    default_prod_url = f"https://{vercel_url}" if vercel_url else "http://localhost:5000"
    APP_URL = os.getenv("APP_URL", default_prod_url).rstrip("/")

    PORTAL_NAME = os.getenv("PORTAL_NAME", "Online Test Portal")
    INSTITUTE_NAME = os.getenv("INSTITUTE_NAME", "GVT")
