from fastapi import FastAPI
from app.database import init_db
from app.routers import auth_router, users_router
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(fastapi_app: FastAPI):
    init_db()  # tables initialization with retry
    yield

app = FastAPI(title="Phonebook Auth API", lifespan=lifespan)

# Connecting routers
app.include_router(auth_router.auth_router, prefix="/auth", tags=["Auth"])
app.include_router(users_router.users_router, prefix="/users", tags=["Users"])
