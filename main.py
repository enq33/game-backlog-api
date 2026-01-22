from fastapi import FastAPI
from routers.games import router as game_router
from database import engine, Base
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

        yield


app = FastAPI(lifespan=lifespan,
              title="Game Backlog API")

app.include_router(game_router)
