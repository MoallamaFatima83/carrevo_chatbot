"""Authentication helpers: password hashing + JWT access & refresh token issuing/verification."""

import os
from datetime import datetime, timedelta, timezone
from functools import wraps

import jwt
from dotenv import load_dotenv
from flask import current_app, request, jsonify, g
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"), override=False)

SECRET_KEY = os.getenv("JWT_SECRET")
if not SECRET_KEY:
    raise RuntimeError("JWT_SECRET must be set in the environment or backend/.env")
if len(SECRET_KEY) < 32:
    raise RuntimeError("JWT_SECRET must be at least 32 characters")

try:
    ACCESS_TOKEN_EXPIRY_MINUTES = max(5, int(os.getenv("ACCESS_TOKEN_EXPIRY_MINUTES", "120")))
except (TypeError, ValueError):
    ACCESS_TOKEN_EXPIRY_MINUTES = 120

try:
    REFRESH_TOKEN_EXPIRY_DAYS = max(1, int(os.getenv("REFRESH_TOKEN_EXPIRY_DAYS", "14")))
except (TypeError, ValueError):
    REFRESH_TOKEN_EXPIRY_DAYS = 14

TOKEN_EXPIRY_HOURS = ACCESS_TOKEN_EXPIRY_MINUTES / 60.0


def hash_password(password: str) -> str:
    return generate_password_hash(password, method="scrypt")


def verify_password(password: str, password_hash: str) -> bool:
    return check_password_hash(password_hash, password)


def generate_token(user_id: int, username: str, token_version: int = 0) -> str:
    payload = {
        "user_id": user_id,
        "username": username,
        "ver": token_version,
        "token_type": "access",
        "exp": datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRY_MINUTES),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def generate_refresh_token(user_id: int, username: str, token_version: int = 0) -> str:
    payload = {
        "user_id": user_id,
        "username": username,
        "ver": token_version,
        "token_type": "refresh",
        "exp": datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def decode_token(token: str, expected_type: str = None):
    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=["HS256"],
        options={"require": ["exp", "user_id", "username", "ver"]},
    )
    token_type = payload.get("token_type")
    if expected_type == "access" and token_type == "refresh":
        raise jwt.InvalidTokenError("Refresh token cannot be used as access token")
    if expected_type == "refresh" and token_type != "refresh":
        raise jwt.InvalidTokenError("Expected a refresh token")
    return payload


def token_required(f):
    """Route decorator: requires a valid 'Authorization: Bearer <token>' access header.
    Sets g.user_id and g.username on success."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Missing or invalid Authorization header"}), 401
        token = auth_header.split(" ", 1)[1]
        try:
            payload = decode_token(token, expected_type="access")
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Session expired, please log in again", "code": "token_expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token"}), 401
        user_id = payload.get("user_id")
        username = payload.get("username")
        token_version = payload.get("ver")
        if type(user_id) is not int or not isinstance(username, str) or type(token_version) is not int:
            return jsonify({"error": "Invalid token"}), 401
        try:
            from db import get_user_token_version

            current_version = get_user_token_version(user_id)
        except Exception:
            current_app.logger.exception("Session validation failed")
            return jsonify({"error": "authentication is temporarily unavailable"}), 503
        if current_version is None or token_version != current_version:
            return jsonify({"error": "Session expired, please log in again", "code": "token_revoked"}), 401
        g.user_id = user_id
        g.username = username
        return f(*args, **kwargs)
    return wrapper
