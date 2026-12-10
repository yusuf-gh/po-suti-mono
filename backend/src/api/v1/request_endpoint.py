from fastapi import APIRouter, BackgroundTasks, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from core import get_db
from repository import RequestRepository, format_request_message, send_telegram
from schema import RequestCreate, RequestResponse

router = APIRouter(prefix="/requests", tags=["requests"])

@router.post("/create-client-request", response_model=RequestResponse, status_code=status.HTTP_201_CREATED)
async def create_request(
    data: RequestCreate,
    background: BackgroundTasks,
    session: AsyncSession = Depends(get_db),
):
    obj = await RequestRepository(session).create(data)

    background.add_task(send_telegram, format_request_message(obj))
    return RequestResponse.model_validate(obj)