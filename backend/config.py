import os
from dotenv import load_dotenv
from sqlalchemy import URL

load_dotenv()

class Config:

    TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
    TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
    TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")

    DB_USE_SSL = os.getenv("DB_USE_SSL", "true").lower() == "true"

    SQLALCHEMY_DATABASE_URI = URL.create(
        drivername=os.getenv("DB_DRIVER"),
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME"),
        query={"sslmode": "require"} if DB_USE_SSL else {},
    )

    if DB_USE_SSL:
        SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    SQLALCHEMY_TRACK_MODIFICATIONS = False


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")