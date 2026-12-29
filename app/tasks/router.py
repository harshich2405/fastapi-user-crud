from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.tasks.schemas import TaskCreate, TaskResponse, TaskUpdate
from app.tasks.view import create_task, get_all_tasks, get_task_by_id, update_task, delete_task


router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task_endpoint(task_data: TaskCreate, db: Session = Depends(get_db)):
    new_task = create_task(db, task_data)
    if new_task is None:
        raise HTTPException(
            status_code=404,
            detail="User Not found"
        )
    if new_task == "duplicate":
        raise HTTPException(
            status_code=409,
            detail="An identical task already exists for this user"
        )
    return new_task

@router.get("", response_model=list[TaskResponse])
def get_all_tasks_endpoint(db: Session = Depends(get_db)):
    tasks = get_all_tasks(db)
    return tasks

@router.get("/{task_id}", response_model=TaskResponse)
def get_task_by_id_endpoint(task_id: int, db: Session = Depends(get_db)):
    task = get_task_by_id(db, task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task

@router.put("/{task_id}", response_model=TaskResponse)
def update_task_endpoint(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db)
):
    updated_task = update_task(db, task_id, task_data)

    if updated_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    if updated_task == "user_not_found":
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if updated_task == "duplicate":
        raise HTTPException(
            status_code=409,
            detail="An identical task already exists for this user"
        )

    return updated_task

@router.delete("/{task_id}")
def delete_task_endpoint(task_id: int, db: Session = Depends(get_db)):
    deleted_task = delete_task(db, task_id)
    if deleted_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    return {"message": "Task deleted successfully"}