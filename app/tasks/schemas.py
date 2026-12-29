from pydantic import BaseModel, ConfigDict, FutureDate, Field
from enum import Enum
from datetime import date

class Priority(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class TaskStatus(str, Enum):
    NEW = "New"
    IN_PROGRESS = "In Progress"
    HOLD = "Hold"
    COMPLETED = "Completed"


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    priority: Priority
    deadline: FutureDate
    status: TaskStatus = TaskStatus.NEW
    user_id: int | None = None
# Making user_id optional preserves compatibility with existing task creation behavior.

class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str = Field(min_length=1, max_length=200)
    priority: Priority
    deadline: date
    status: TaskStatus
    user_id: int | None

class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    priority: Priority
    deadline: FutureDate
    status: TaskStatus
    user_id: int | None = None