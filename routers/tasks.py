from typing import Optional
from fastapi import APIRouter, HTTPException
from sqlalchemy import select, or_

from models import TaskModel
from schemas import TaskSchema, TaskGetSchema
from dependencies import SessionDep, PaginationDep

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("", summary="Получить список задач", description="Отдает список всех задач", response_model=list[TaskGetSchema])
async def get_tasks(
    session: SessionDep,
    pagination: PaginationDep,
    status: Optional[bool] = None,
    search: Optional[str] = None
):
    query = select(TaskModel)

    if status is not None:
        query = query.where(TaskModel.status == status)

    if search:
        search_pattern = f"%{search}%"
        query = query.where(or_(TaskModel.title.ilike(search_pattern), TaskModel.description.ilike(search_pattern)))

    query = query.order_by(TaskModel.id).limit(pagination.limit).offset(pagination.offset)

    result = await session.execute(query)
    tasks = result.scalars().all()

    return tasks

@router.get("/{id}", summary="Получить задачу по ID", description="Отдает одну задачу по ID", response_model=TaskGetSchema)
async def get_task_id(id: int, session: SessionDep):
    result = await session.execute(
        select(TaskModel).where(TaskModel.id == id)
    )
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")

    return task

@router.post("", summary="Создать задачу", description="Создает задачу", status_code=201, response_model=TaskGetSchema)
async def add_task(task: TaskSchema, session: SessionDep):
    new_task = TaskModel(
        title=task.title,
        description=task.description,
        due_date=task.due_date,
        status=task.status
    )

    session.add(new_task)
    await session.commit()
    await session.refresh(new_task)

    return new_task

@router.put("/{id}", summary="Обновить задачу", description="Обновляет задачу по ID", response_model=TaskGetSchema)
async def update_task(id: int, task: TaskSchema, session: SessionDep):
    result = await session.execute(
        select(TaskModel).where(TaskModel.id == id)
    )
    db_task = result.scalar_one_or_none()

    if not db_task:
        raise HTTPException(status_code=404, detail="Задача не найдена")

    db_task.title = task.title
    db_task.description = task.description
    db_task.due_date = task.due_date
    db_task.status = task.status

    await session.commit()
    await session.refresh(db_task)
    return db_task

@router.patch("/{id}", summary="Переключить статус задачи", response_model=TaskGetSchema)
async def toggle_task_status(id: int, session: SessionDep):
    result = await session.execute(
        select(TaskModel).where(TaskModel.id == id)
    )
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")

    task.status = not task.status

    await session.commit()
    await session.refresh(task)

    return task

@router.delete("/{id}", summary="Удалить задачу", description="Удаляет задачу по ID")
async def delete_task(id: int, session: SessionDep):
    result = await session.execute(
        select(TaskModel).where(TaskModel.id == id)
    )
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")

    await session.delete(task)
    await session.commit()

    return task