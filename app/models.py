from pydantic import BaseModel, conint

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
    sort_field: str = None
    sort_order: str = None

class PriorityUpdateRequest(BaseModel):
    priority: conint(ge=1, le=5) = 1

class TitleUpdateRequest(BaseModel):
    title: str

