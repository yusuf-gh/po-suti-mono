from typing import Optional, Sequence
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from model import Request, RequestStatus
from schema import RequestUpdateStatus, RequestCreate, RequestResponse

class RequestRepository:
    def __init__(self, session: AsyncSession):
        self.session = session


    async def create(self, data: RequestCreate, db: AsyncSession) -> RequestResponse:


