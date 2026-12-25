from sqlalchemy.orm import Session
from app.tasks.models import Task
from app.tasks.schemas import TaskCreate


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