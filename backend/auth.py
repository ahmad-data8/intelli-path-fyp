from datetime import datetime, timedelta
import hashlib
import os
from typing import Optional

SECRET_KEY = os.getenv("JWT_SECRET_KEY", "fyp1-dev-secret-key")
TOKEN_EXPIRE_MINUTES = 60


def hash_password(password: str) -> str:
  """Hash a plain-text password using SHA-256."""
  return hashlib.sha256(password.encode("utf-8")).hexdigest()


def verify_password(plain_password: str, hashed_password: str) -> bool:
  """Verify a plain-text password against its stored hash."""
  return hash_password(plain_password) == hashed_password


def create_access_token(
    user_id: int, role: str, expires_delta: Optional[timedelta] = None
) -> dict:
  """Create a lightweight token payload for RBAC authentication."""
  expire = datetime.utcnow() + (
      expires_delta or timedelta(minutes=TOKEN_EXPIRE_MINUTES)
  )
  return {
      "sub": str(user_id),
      "role": role,
      "exp": expire.isoformat(),
  }


def has_role(user_role: str, allowed_roles: list) -> bool:
  """Check whether a user's role is permitted to access a route."""
  return user_role in allowed_roles
