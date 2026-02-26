from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

from app.db.config import ASYNC_DATABASE_URL, ECHO

if not ASYNC_DATABASE_URL:
    raise ValueError(
        "ASYNC_DATABASE_URL or DATABASE_URL is not set. "
        "Example: DATABASE_URL=postgresql://user:password@localhost:5432/dbname"
    )

async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=ECHO,
    future=True,
)

AsyncSessionLocal = async_sessionmaker(
    async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)


async def get_session():
    async with AsyncSessionLocal() as session:
        yield session
