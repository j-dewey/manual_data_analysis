import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-change-me")
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "jwt-secret-change-me")

    JWT_TOKEN_LOCATION = ["cookies"]
    JWT_ACCESS_COOKIE_NAME = "access_token"
    JWT_COOKIE_SECURE = True  # False only for local dev
    JWT_COOKIE_CSRF_PROTECT = True  # IMPORTANT
    JWT_ACCESS_TOKEN_EXPIRES = 900  # 15 minutes
