from pydantic import BaseModel, conint
from enum import Enum

class TaskCreate(BaseModel):
    title: str
    description: str = ""
    priority: int = 1

class Task(BaseModel):
    id: int
    title: str
    description: str
    priority: int
    completed: bool = False

class PriorityUpdateRequest(BaseModel):
    priority: conint(ge=1, le=5) = 1

class TaskStatus(str, Enum):
    COMPLETED = 'completed'
    PENDING = 'pending'

class SortField(str, Enum):
    PRIORITY = 'priority'
    CREATION_DATE = 'creation_date'

class SortOrder(str, Enum):
    ASC = 'asc'
    DESC = 'desc'

