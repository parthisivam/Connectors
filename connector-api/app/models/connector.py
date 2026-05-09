from sqlalchemy import Column, Integer, String, JSON, Boolean
from app.db.base import Base


class Connector(Base):
    __tablename__ = "connectors"
    id = Column(Integer, primary_key=True, index=True)
    connector_id = Column(String, unique=False, index=True)
    name = Column(String, index=True)
    config = Column(JSON, nullable=True)
    owner = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
