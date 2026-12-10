from sqlalchemy.ext.asyncio import AsyncSession

from model import Request
from schema import RequestCreate


class RequestRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, data: RequestCreate) -> Request:
        obj = Request(**data.model_dump())

        self.session.add(obj)
        await self.session.commit()
        await self.session.refresh(obj)
        return obj
