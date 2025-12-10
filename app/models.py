from sqlalchemy import Column, Integer, String
from app.database import Base

# User data table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    firstname = Column(String, nullable=False)
    lastname = Column(String, nullable=False, index=True)
    phone_number = Column(String, nullable=False)
    age = Column(Integer, nullable=False)

# User for auth table
class UserAuthDB(Base):
    __tablename__ = "auth_users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False, index=True)
    password = Column(String, nullable=False)
