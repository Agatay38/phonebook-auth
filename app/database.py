import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import settings
import time

# SQLAlchemy engine
DATABASE_URL = os.getenv("DATABASE_URL", settings.DATABASE_URL)
engine = create_engine(DATABASE_URL, echo=True, future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def init_db(retries: int = 5, delay: float = 2.0):
    """
    Retrying connect to Database.
    Creates all tables, if empty.
    """
    for attempt in range(1, retries + 1):
        try:
            # trying to connect
            with engine.connect() as conn:
                print("Database connection successful")
            # Create tables
            from app import models
            Base.metadata.create_all(bind=engine)
            return
        except Exception as e:
            print(f"Database connection failed (attempt {attempt}/{retries}): {e}")
            if attempt == retries:
                raise
            time.sleep(delay)
