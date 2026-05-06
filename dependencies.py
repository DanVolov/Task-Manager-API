from typing import Annotated
from fastapi import Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_session
from schemas import PaginationParams

SessionDep = Annotated[AsyncSession, Depends(get_session)]

def pagination_params(
    limit: int = Query(5, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    return PaginationParams(limit=limit, offset=offset)

PaginationDep = Annotated[PaginationParams, Depends(pagination_params)]