from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.schemas import User
from app.crud import get_user_lastname, create_user
from app.database import SessionLocal
from app.auth import Auth

users_router = APIRouter()
security = HTTPBearer()
auth_handler = Auth()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@users_router.post("/add-user/", response_model=User)
def add_user(
    user: User,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    auth_handler.decode_token(credentials.credentials)
    return create_user(db, user)

@users_router.get("/get-user/", response_model=User)
def get_user(lastname: str, db: Session = Depends(get_db)):
    db_user = get_user_lastname(db, lastname)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
