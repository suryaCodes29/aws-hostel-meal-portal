
import os
from urllib.parse import quote_plus

try:
    from dotenv import load_dotenv
except ModuleNotFoundError:
    def load_dotenv(*args, **kwargs):
        return False


load_dotenv()


class Config:

    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "3306")
    DB_NAME = os.getenv("DB_NAME", "hostel_meal_portal")

    DB_SSL_CA = os.getenv("DB_SSL_CA", "")

    ENCODED_PASSWORD = quote_plus(DB_PASSWORD)
    ENCODED_USER = quote_plus(DB_USER)

    DATABASE_URL = (
        f"mysql+pymysql://"
        f"{ENCODED_USER}:"
        f"{ENCODED_PASSWORD}"
        f"@{DB_HOST}:{DB_PORT}/"
        f"{DB_NAME}"
    )

    if DB_SSL_CA:
        DATABASE_URL += (
            f"?ssl_ca={quote_plus(DB_SSL_CA)}"
            f"&ssl_verify_cert=true"
            f"&ssl_verify_identity=true"
        )

    SQLALCHEMY_DATABASE_URI = DATABASE_URL

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    APP_TIMEZONE = os.getenv(
        "APP_TIMEZONE",
        "Asia/Kolkata"
    )

    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY",
        "change-this-secret-key"
    )
