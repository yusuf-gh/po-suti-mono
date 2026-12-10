from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict
from model import RequestStatus


class RequestBase(BaseModel):
    name: str
    phone: str
    description: Optional[str] = None

class RequestCreate(RequestBase):
    pass

class RequestUpdateStatus(BaseModel):
    status: Optional[RequestStatus] = None

class RequestResponse(RequestBase):
    id: str
    name:str
    description: str
    status: RequestStatus
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)