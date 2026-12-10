from contextlib import asynccontextmanager

from fastapi import FastAPI

from admin import setup_admin
from core import Base, engine
from api.v1 import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)
app.include_router(router)
setup_admin(app)