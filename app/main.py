from fastapi import FastAPI
from app.models import TaskCreate, Task

app = FastAPI(title="Demo Task Tracker")

# In-memory store (placeholder for database)
tasks: list[Task] = []


@app.get("/tasks")
def list_tasks():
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
    return {"error": "not found"}
