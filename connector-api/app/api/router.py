from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.connector import ConnectorCreate, ConnectorOut, ConnectorUpdate
from app.db.base import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.connectors import test_connector
from app.crud.connector import create_connector, update_connector, get_connector_by_id
from typing import Dict

router = APIRouter()


@router.post("/connectors/test", response_model=dict)
async def test_connection(payload: ConnectorCreate, db: AsyncSession = Depends(get_db)):
    """Test connection - does not save to DB"""
    ok = await test_connector(payload.connector_id, payload.config.dict() if payload.config else {})
    if not ok:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Test connection failed")
    return {"ok": True}


@router.post("/connectors/verify_save", response_model=ConnectorOut)
async def verify_and_save(payload: ConnectorCreate, db: AsyncSession = Depends(get_db)):
    ok = await test_connector(payload.connector_id, payload.config.dict() if payload.config else {})
    if not ok:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Verification failed")
    data = payload.dict()
    conn = await create_connector(db, {**data, "owner": (payload.config.owner if payload.config else None)})
    return conn


@router.put("/connectors/{id}", response_model=ConnectorOut)
async def update(id: int, payload: ConnectorUpdate, db: AsyncSession = Depends(get_db)):
    # Optionally re-test connection with new config
    if payload.config:
        ok = await test_connector("", payload.config.dict())
        if not ok:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Updated config failed test")
    updated = await update_connector(db, id, {k: v for k, v in payload.dict(exclude_unset=True).items()})
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Connector not found")
    return updated
