from sqlalchemy.orm import Session
from app import models, schemas

def get_user_lastname(db: Session, lastname: str):
    return db.query(models.User).filter(models.User.lastname == lastname).first()

def create_user(db: Session, user: schemas.User):
    """
    Get pydantic-model user — also support .dict() (v1) and .model_dump() (v2).
    """
    if hasattr(user, "model_dump"):
        payload = user.model_dump()
    elif hasattr(user, "dict"):
        payload = user.dict()
    else:
        # if already posted dict
        payload = dict(user)

    db_user = models.User(**payload)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
