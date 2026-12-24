from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from app.models import TaskCreate, Task, PriorityUpdateRequest
from pydantic import BaseModel, ValidationError

app = FastAPI(title="Demo Task Tracker")

# In-memory store (placeholder for database)
tasks: list[Task] = []

class TitleUpdateRequest(BaseModel):
    title: str

@app.get("/tasks")
def list_tasks(completed: str = None):
    if completed is not None:
        if completed.lower() == 'true':
            completed_filter = True
        elif completed.lower() == 'false':
            completed_filter = False
        else:
            raise HTTPException(status_code=400, detail="Invalid value for 'completed'. Must be 'true' or 'false'.")
        return [task for task in tasks if task.completed == completed_filter]
    return tasks

@app.post("/tasks")
def create_task(task: TaskCreate):
    new_task = Task(
        id=len(tasks) + 1,
        title=task.title,
        description=task.description,
        priority=task.priority,
    )
    tasks.append(new_task)
    return new_task

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.patch("/tasks/{task_id}/complete")
def toggle_task_completion(task_id: int):
    for task in tasks:
        if task.id == task_id:
            task.completed = not task.completed
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.patch("/tasks/{task_id}/priority")
def update_task_priority(task_id: int, priority_update: PriorityUpdateRequest):
    for task in tasks:
        if task.id == task_id:
            if 1 <= priority_update.priority <= 5:
                task.priority = priority_update.priority
                return task
            else:
                raise HTTPException(status_code=422, detail="Priority must be between 1 and 5")
    raise HTTPException(status_code=404, detail="Task not found")

@app.patch("/tasks/{task_id}/title")
def update_task_title(task_id: int, title_update: TitleUpdateRequest):
    for task in tasks:
        if task.id == task_id:
            if not title_update.title:
                raise HTTPException(status_code=422, detail="Title cannot be empty")
            task.title = title_update.title
            return task
    raise HTTPException(status_code=404, detail="Task not found")

