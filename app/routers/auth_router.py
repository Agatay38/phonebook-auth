from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app import models, schemas, database, auth
from sqlalchemy.exc import IntegrityError

auth_router = APIRouter()
security = HTTPBearer()
auth_handler = auth.Auth()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@auth_router.post("/signup")
def signup(user_details: schemas.AuthModel, db: Session = Depends(get_db)):
    hashed_password = auth_handler.encode_password(user_details.password)
    user = models.UserAuthDB(username=user_details.username, password=hashed_password)
    try:
        db.add(user)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Account already exists")
    return {"message": "Signup successful"}

@auth_router.post("/login")
def login(user_details: schemas.AuthModel, db: Session = Depends(get_db)):
    user = db.query(models.UserAuthDB).filter(models.UserAuthDB.username == user_details.username).first()
    if not user or not auth_handler.verify_password(user_details.password, user.password):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    return {
        "access_token": auth_handler.encode_token(user.username),
        "refresh_token": auth_handler.encode_refresh_token(user.username)
    }

@auth_router.post("/logout")
def logout(credentials: HTTPAuthorizationCredentials = Depends(security)):
    auth_handler.logout(credentials.credentials)
    return {"message": "Logout successful"}
