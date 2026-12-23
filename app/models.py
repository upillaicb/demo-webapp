from pydantic import BaseModel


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
