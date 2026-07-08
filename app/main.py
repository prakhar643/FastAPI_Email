from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import create_db
from app import models
from app.routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db()
    yield


app = FastAPI(
    title="Email Background API",
    lifespan=lifespan
)


app.include_router(router)