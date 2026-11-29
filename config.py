"""Налаштування. Секрети беруться зі змінних середовища, а не з коду."""
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
    DEBUG = os.environ.get("FLASK_DEBUG") == "1"
    DATABASE_PATH = os.environ.get(
        "DATABASE_PATH", os.path.join(BASE_DIR, "business_empire.db")
    )
    # None = дозволено лише той самий сайт. Кілька адрес — через кому.
    CORS_ORIGINS = (
        os.environ["CORS_ORIGINS"].split(",")
        if os.environ.get("CORS_ORIGINS")
        else None
    )
    DEFAULT_LOCALE = "uk"
    TESTING = False


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test-secret"
