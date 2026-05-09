from pydantic import BaseModel, Field
from typing import Optional, Dict


class ConnectorConfig(BaseModel):
    api_url: Optional[str]
    token: Optional[str]
    password: Optional[str]
    owner: Optional[str]
    extra: Optional[Dict] = None


class ConnectorCreate(BaseModel):
    connector_id: str = Field(..., description="Connector type id, e.g. github, gitlab")
    name: str
    config: ConnectorConfig


class ConnectorUpdate(BaseModel):
    name: Optional[str]
    config: Optional[ConnectorConfig]


class ConnectorOut(BaseModel):
    id: int
    connector_id: str
    name: str
    config: Optional[Dict]
    owner: Optional[str]

    class Config:
        orm_mode = True
