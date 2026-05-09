from .base import engine, Base

async def init_db():
    # Create tables for development convenience. Use Alembic for real migrations.
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
