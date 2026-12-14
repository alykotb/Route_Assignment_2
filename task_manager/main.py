from fastapi import FastAPI,HTTPException
from schemas import TaskCreate, TaskUpdate, TaskResponse
from models import Task

app = FastAPI()

TASKS = {}

TASK_ID = 1

def task_params(task:TaskCreate):
    return Task(task_id=TASK_ID, status = "running" ,**task.model_dump()) #serialization as bridge

def update_params(task:TaskCreate):
    return Task(task_id=TASK_ID, status = "running" ,**task.model_dump())

def task_to_dict(data:Task):
    return {
              "task_id": data.task_id,
              "title":data.title,
              "priority":data.priority,
              "description":data.description,
              "status": data.status
     }

@app.post("/tasks")
def create_tasks(task: TaskCreate):
  task_data = task_params(task)

  global TASK_ID
  TASKS[TASK_ID] = task_data
  TASK_ID+=1
  task_dict = task_to_dict(task_data)

  return TaskResponse(**task_dict)

@app.get("/tasks")
def get_all_tasks():
    response_tasks = []
    for key, task in TASKS.items():
        task_dict = task_to_dict(task)
        response_tasks.append(TaskResponse(**task_dict))
    # print(response_tasks)
    return {"Tasks":response_tasks}

@app.delete("/tasks/{task_id}")
def delete_task(task_id:int):

    for key, task in TASKS.items():
        if task.task_id == task_id:
            TASKS.pop(key)
            return {"message":"Task was removed successfully"}
    raise HTTPException(status_code=404, detail = "Task not found")

@app.patch("/tasks/{task_id}")
def update_task(task_id:int, updated_task:TaskUpdate):
    for key, task in TASKS.items():
        if task.task_id == task_id:
            update_dict = updated_task.model_dump(exclude_none=True)
            task_dict = task_to_dict(task)
            for attribute, value in update_dict.items():
                task_dict[attribute] = value
            new_task = Task(**task_dict)
            TASKS[key] = new_task
            return {"message":"Task was update successfully", "Task update":TaskResponse(**task_dict)}
    raise HTTPException(status_code=404, detail = "Task not found")

import uvicorn
uvicorn.run(app, host = "127.0.0.1", port = 8001)