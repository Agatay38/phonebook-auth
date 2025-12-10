from jose import jwt, JWTError, ExpiredSignatureError
from passlib.context import CryptContext
from fastapi import HTTPException
from datetime import datetime, timedelta
from app.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class Auth:
    # Use vocabulary in class to storage Blacklist
    _blacklisted_tokens = set()

    def encode_password(self, password: str) -> str:
        return pwd_context.hash(password)

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)

    def encode_token(self, username: str) -> str:
        payload = {
            "exp": datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
            "iat": datetime.utcnow(),
            "sub": username,
        }
        return jwt.encode(payload, settings.JWT_SECRET, algorithm="HS256")

    def encode_refresh_token(self, username: str) -> str:
        payload = {
            "exp": datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
            "iat": datetime.utcnow(),
            "sub": username,
        }
        return jwt.encode(payload, settings.JWT_SECRET, algorithm="HS256")

    def decode_token(self, token: str) -> str:
        if token in Auth._blacklisted_tokens:
            raise HTTPException(status_code=401, detail="Token has been revoked")
        try:
            payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
            return payload["sub"]
        except ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Token expired")
        except JWTError:
            raise HTTPException(status_code=401, detail="Invalid token")

    def logout(self, token: str):
        Auth._blacklisted_tokens.add(token)
