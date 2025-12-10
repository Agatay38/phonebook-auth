from pydantic import BaseModel

# Pydantic v2: for compatibility with ORM set -  from_attributes=True
class User(BaseModel):
    firstname: str
    lastname: str
    phone_number: str
    age: int

    model_config = {
        "from_attributes": True
    }

class AuthModel(BaseModel):
    username: str
    password: str

    model_config = {
        "from_attributes": True
    }
