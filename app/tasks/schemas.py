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

class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str = Field(min_length=1, max_length=200)
    priority: Priority
    deadline: date
    status: TaskStatus

class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    priority: Priority
    deadline: FutureDate
    status: TaskStatus    
