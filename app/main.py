from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import app.db_model
import app.crudOperation as crud
from app.db import sessionLocal, engine
from app.model import  TaskCreate, TaskUpdate, TaskResponse
from apscheduler.schedulers.background import BackgroundScheduler

app.db_model.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/tasks/", response_model=list[TaskResponse])
def get_all_tasks(db: Session = Depends(get_db)):
    return crud.getAll(db)


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task_by_id(task_id: int, db: Session = Depends(get_db)):
    return crud.getTaskByID(task_id, db)
    
@app.post("/tasks/", response_model=TaskResponse)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return crud.createTask(task, db)


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    return crud.updateTask(task_id, task, db)

@app.put("/tasks/{task_id}/task-completed", response_model=TaskResponse)
def mark_task_completed(task_id: int, db: Session = Depends(get_db)):
    return crud.markTaskCompleted(task_id, db)

@app.delete("/tasks/{task_id}", response_model=TaskResponse)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    return crud.deleteTask(task_id, db)

@app.delete("/tasks/{task_id}/permanent", response_model=TaskResponse)
def delete_task_permanent(task_id: int, db: Session = Depends(get_db)):
    return crud.deleteTaskPermanently(task_id, db)

@app.get("/trash/", response_model=list[TaskResponse])
def get_all_deletedTasks(db: Session = Depends(get_db)):
    return crud.getDeletedTask(db)

@app.put("/tasks/{task_id}/restore", response_model=TaskResponse)
def restore_task(task_id: int, db: Session = Depends(get_db)):
    return crud.restoreDeletedTask(task_id, db)


def delete_expired_tasks():
    return crud.clearTrash()

scheduler = BackgroundScheduler()
scheduler.add_job(delete_expired_tasks, 'interval', days=1)  # run daily
scheduler.start()