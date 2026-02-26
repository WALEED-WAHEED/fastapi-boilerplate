from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.auth import router as auth_router
from app.db.session import async_engine, get_session


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        async with async_engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        print("Database connection established")
    except Exception as e:
        print("Database connection failed:", e)
        raise e
    yield
    await async_engine.dispose()
    print("Connection pool closed")


app = FastAPI(
    title="FastAPI Boilerplate",
    description="FastAPI boilerplate with PostgreSQL and Alembic",
    version="1.0.0",
    root_path="/api",
    lifespan=lifespan,
)

app.include_router(auth_router)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/db")
async def db_check(session: AsyncSession = Depends(get_session)):
    await session.execute(text("SELECT 1"))
    return {"database": "connected"}
