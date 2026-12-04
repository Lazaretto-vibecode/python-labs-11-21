from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Список задач")
class Task(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    done: bool = False

tasks: dict[int, Task] = {}
next_id = 1

@app.get("/tasks")
def list_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(404, "Задача не найдена")
    return tasks[task_id]

@app.post("/tasks", status_code=201)
def create_task(task: Task):
    global next_id
    task_id = next_id
    next_id += 1
    tasks[task_id] = task
    return {"id": task_id, **task.model_dump()}

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    get_task(task_id)
    tasks[task_id] = task
    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    get_task(task_id)
    del tasks[task_id]
    return {"message": "Удалено"}
