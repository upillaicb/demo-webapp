from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from app.models import TaskCreate, Task, PriorityUpdateRequest, TaskStatus, SortField, SortOrder
from typing import List

app = FastAPI(title="Demo Task Tracker")

# In-memory store (placeholder for database)
tasks: list[Task] = []

def sort_tasks(tasks: List[Task], sort_field: SortField, sort_order: SortOrder) -> List[Task]:
    reverse = sort_order == SortOrder.DESC
    if sort_field == SortField.PRIORITY:
        return sorted(tasks, key=lambda x: x.priority, reverse=reverse)
    elif sort_field == SortField.CREATION_DATE:
        return sorted(tasks, key=lambda x: x.id, reverse=reverse)  # Assuming ID reflects creation order
    return tasks

@app.get("/tasks")
def list_tasks(
    completed: TaskStatus = None,
    sort_field: SortField = None,
    sort_order: SortOrder = SortOrder.ASC,
    search_query: str = None
):
    filtered_tasks = tasks
    if completed == TaskStatus.COMPLETED:
        filtered_tasks = [task for task in tasks if task.completed]
    elif completed == TaskStatus.PENDING:
        filtered_tasks = [task for task in tasks if not task.completed]
    
    if search_query:
        search_query = search_query.lower()
        filtered_tasks = [task for task in filtered_tasks if search_query in task.title.lower()]
    
    sorted_tasks = sort_tasks(filtered_tasks, sort_field, sort_order)
    if not sorted_tasks:
        return JSONResponse(content={'message': 'No tasks match your query'}, status_code=200)
    return sorted_tasks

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

