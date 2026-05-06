from pydantic import BaseModel, Field
from datetime import date

class TaskSchema(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=250)
    due_date: date
    status: bool = Field(default=False)

class TaskGetSchema(BaseModel):
    id: int
    title: str
    description: str
    due_date: date
    status: bool

    model_config = {"from_attributes": True}

class PaginationParams(BaseModel):
    limit: int = Field(5, ge=1, le=100, description="Количество элементов на странице")
    offset: int = Field(0, ge=0, description="Смещение для пагинации")