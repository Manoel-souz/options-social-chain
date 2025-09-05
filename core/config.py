import os
from typing import Optional


ENV: str = os.getenv("ENV", "development")
LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

DATABASE_URL: str = os.getenv(
	"DATABASE_URL",
	"sqlite:///./socialchain.db",
)

OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")

CLOUDINARY_CLOUD_NAME: Optional[str] = os.getenv("CLOUDINARY_CLOUD_NAME")
CLOUDINARY_API_KEY: Optional[str] = os.getenv("CLOUDINARY_API_KEY")
CLOUDINARY_API_SECRET: Optional[str] = os.getenv("CLOUDINARY_API_SECRET")
CLOUDINARY_URL: Optional[str] = os.getenv("CLOUDINARY_URL")

LINKEDIN_CLIENT_ID: Optional[str] = os.getenv("LINKEDIN_CLIENT_ID")
LINKEDIN_CLIENT_SECRET: Optional[str] = os.getenv("LINKEDIN_CLIENT_SECRET")
LINKEDIN_REDIRECT_URI: Optional[str] = os.getenv("LINKEDIN_REDIRECT_URI")

META_APP_ID: Optional[str] = os.getenv("META_APP_ID")
META_APP_SECRET: Optional[str] = os.getenv("META_APP_SECRET")
FB_PAGE_ID: Optional[str] = os.getenv("FB_PAGE_ID")
IG_BUSINESS_ID: Optional[str] = os.getenv("IG_BUSINESS_ID")

SECRET_KEY: str = os.getenv("SECRET_KEY", "change_me")
