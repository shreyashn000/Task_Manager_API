import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "development-secret-key")
    JWT_SECRET_KEY = os.environ.get(
        "JWT_SECRET_KEY", "development-jwt-secret-key"
    )

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + os.path.join(BASE_DIR, "instance", "tasks.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
