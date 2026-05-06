from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import engine, Base
from routers import tasks
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(
    title="Task Manager API",
    description="API для управления задачами",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(tasks.router)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)