from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from app.models import TaskCreate, Task, PriorityUpdateRequest
from pydantic import BaseModel, ValidationError

app = FastAPI(title="Demo Task Tracker")

# In-memory store (placeholder for database)
tasks: dict[int, Task] = {}

@app.get("/tasks")
def list_tasks(completed: str = None):
    if completed is not None:
        if completed.lower() == 'true':
            completed_filter = True
        elif completed.lower() == 'false':
            completed_filter = False
        else:
            raise HTTPException(status_code=400, detail="Invalid value for 'completed'. Must be 'true' or 'false'.")
        return [task for task in tasks.values() if task.completed == completed_filter]
    return list(tasks.values())

@app.post("/tasks")
def create_task(task: TaskCreate):
    new_task_id = max(tasks.keys(), default=0) + 1
    new_task = Task(
        id=new_task_id,
        title=task.title,
        description=task.description,
        priority=task.priority,
    )
    tasks[new_task_id] = new_task
    return new_task

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = tasks.get(task_id)
    if task:
        return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.patch("/tasks/{task_id}/complete")
def toggle_task_completion(task_id: int):
    task = tasks.get(task_id)
    if task:
        task.completed = not task.completed
        return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.patch("/tasks/{task_id}/priority")
def update_task_priority(task_id: int, priority_update: PriorityUpdateRequest):
    task = tasks.get(task_id)
    if task:
        if 1 <= priority_update.priority <= 5:
            task.priority = priority_update.priority
            return task
        else:
            raise HTTPException(status_code=422, detail="Priority must be between 1 and 5")
    raise HTTPException(status_code=404, detail="Task not found")

@app.patch("/tasks/{task_id}/title")
def update_task_title(task_id: int, title_update: TitleUpdateRequest):
    task = tasks.get(task_id)
    if task:
        if not title_update.title:
            raise HTTPException(status_code=422, detail="Title cannot be empty")
        task.title = title_update.title
        return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id in tasks:
        del tasks[task_id]
        return JSONResponse(content={"deleted": True, "task_id": task_id}, status_code=200)
    raise HTTPException(status_code=404, detail="Task not found")

