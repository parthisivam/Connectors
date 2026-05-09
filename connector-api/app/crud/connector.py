from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.connector import Connector
from typing import Optional


async def get_connector_by_id(db: AsyncSession, id: int) -> Optional[Connector]:
    res = await db.execute(select(Connector).where(Connector.id == id))
    return res.scalars().first()


async def create_connector(db: AsyncSession, connector_data: dict) -> Connector:
    conn = Connector(**connector_data)
    db.add(conn)
    try:
        await db.commit()
        await db.refresh(conn)
    except IntegrityError:
        await db.rollback()
        raise
    return conn


async def update_connector(db: AsyncSession, id: int, patch: dict) -> Optional[Connector]:
    await db.execute(update(Connector).where(Connector.id == id).values(**patch))
    await db.commit()
    return await get_connector_by_id(db, id)
