from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI

from app.data.db_init import setup_db
from app.web.router import router


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    await setup_db()
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="Social Network Profile Service", lifespan=lifespan)
    app.include_router(router)
    return app


app = create_app()
