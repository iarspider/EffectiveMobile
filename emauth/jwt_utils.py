# emauth/jwt_utils.py
import jwt
from datetime import datetime, timedelta, timezone as pytimezone
from django.conf import settings

def create_access_token(user, permissions: set[str], ttl_hours=12):
    now = datetime.now(tz=pytimezone.utc)
    payload = {
        "sub": str(user.id),
        "email": user.email,
        "is_active": user.is_active,
        "permissions": list(permissions),
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(hours=ttl_hours)).timestamp()),
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET,
        algorithm="HS256"
    )
    return token
