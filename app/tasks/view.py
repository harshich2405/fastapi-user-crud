from sqlalchemy.orm import Session
from app.tasks.models import Task
from app.tasks.schemas import TaskCreate
from sqlalchemy import select

def create_task(db: Session, task_data: TaskCreate):
    new_task = Task(
        title=task_data.title,
        priority=task_data.priority.value,
        deadline=task_data.deadline,
        status=task_data.status.value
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