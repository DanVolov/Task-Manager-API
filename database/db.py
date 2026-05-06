import os
from pathlib import Path
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

BASE_DIR = Path(__file__).parent.parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_URL = f"sqlite+aiosqlite:///{DATABASE_DIR / 'tasks.db'}"

os.makedirs(DATABASE_DIR, exist_ok=True)

engine = create_async_engine(str(DATABASE_URL), echo=False)
new_async_session = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_session() -> AsyncSession:
    async with new_async_session() as session:
        yield session