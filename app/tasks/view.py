from sqlalchemy.orm import Session
from app.tasks.models import Task
from app.tasks.schemas import TaskCreate, TaskUpdate
from sqlalchemy import select
from app.users.models import User


def create_task(db: Session, task_data: TaskCreate):
    if task_data.user_id is not None :
        user = db.get(User, task_data.user_id)
        if user is None:
            return None
    # We're checking whether the task we're about to create already exists with exactly those values.
    # db.scalar executes the SQLAlchemy query and returns the first matching Task object, or None if no match exists.
    existing_task = db.scalar(
        select(Task).where(
            Task.title == task_data.title,
            Task.priority == task_data.priority.value,
            Task.deadline == task_data.deadline,
            Task.status == "New",
            Task.user_id == task_data.user_id
        )
    )
    if existing_task is not None:
        return "duplicate"
    new_task = Task(
        title=task_data.title,
        priority=task_data.priority.value,
        deadline=task_data.deadline,
        status="New",
        user_id=task_data.user_id
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task 

def get_all_tasks(db: Session):
    tasks = db.execute(select(Task)).scalars().all()
    return tasks

def get_task_by_id(db: Session, task_id: int):
    task = db.get(Task, task_id)
    return task

def update_task(db: Session, task_id: int, task_data: TaskUpdate):
    task = db.get(Task, task_id)
    if task is None:
        return None
    if task_data.user_id is not None:
        user = db.get(User, task_data.user_id)
        if user is None:
            return "user_not_found"
    existing_task = db.scalar(
        select(Task).where(
            Task.id != task_id,
            Task.title == task_data.title,
            Task.priority == task_data.priority.value,
            Task.deadline == task_data.deadline,
            Task.status == task_data.status.value,
            Task.user_id == task_data.user_id
        )
    )
    if existing_task is not None:
        return "duplicate"
    task.title = task_data.title
    task.priority = task_data.priority.value
    task.deadline = task_data.deadline
    task.status = task_data.status.value
    task.user_id = task_data.user_id
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int):
    task = db.get(Task, task_id)
    if task is None:
        return None
    db.delete(task)
    db.commit()
    return task
