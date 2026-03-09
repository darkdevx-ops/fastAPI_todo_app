from fastapi import FastAPI
from model import Task


app = FastAPI()

@app.get("/")
def greet():
    return "Hello world"

# list of tasks with 4 demo task
tasks = [
    Task(id=1, task="task1", description="This is a demo task1", status = "pending" ),
    Task(id=2, task="task2", description="This is a demo task2", status = "pending" ),
    Task(id=3, task="task3", description="This is a demo task3", status = "pending" ),
    Task(id=4, task="task4", description="This is a demo task4", status = "pending" ),
]

@app.get("/tasks/")
def get_all_task():
    return tasks


@app.get("/tasks/{task_id}")
def get_product_by_id(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    return {"error": "Task not found"}

@app.post("/tasks/")
def create_task(task: Task):
    tasks.append(task)
    return {"message": "Task created successfully", "task": task}

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    for i in range(len(tasks)):
        if tasks[i].id == task_id:
            tasks[i] = task
            return {"message": "Task updated successfully", "task": task}
    return {"error": "Task not found"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i in range(len(tasks)):
        if tasks[i].id == task_id:
            del tasks[i]
            return {"message": "Task deleted successfully"}
    return {"error": "Task not found"}