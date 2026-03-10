from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import db_model
from db import sessionLocal, engine
from model import Task

db_model.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/tasks/")
def get_all_tasks(db: Session = Depends(get_db)):
    tasks = db.query(db_model.Task).all()
    return tasks


@app.get("/tasks/{task_id}")
def get_task_by_id(task_id: int, db: Session = Depends(get_db)):
    task = db.query(db_model.Task).filter(db_model.Task.id == task_id).first()
    if task:
        return task
    return {"error": "Task not found"}

@app.post("/tasks/")
def create_task(task: Task, db: Session = Depends(get_db)):
    db.add(db_model.Task(**task.model_dump()))
    db.commit()
    return {"message": "Task created successfully", "task": task}


@app.put("/tasks/{task_id}")

def update_task(task_id: int, task: Task, db: Session = Depends(get_db)):
    db_task = db.query(db_model.Task).filter(db_model.Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    db_task.task = task.task
    db_task.description = task.description
    db_task.status = task.status
    db.commit()
    db.refresh(db_task)
    return {"message": "Task updated successfully", "task": db_task}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(db_model.Task).filter(db_model.Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(db_task)
    db.commit()
    return {"message": "Task deleted successfully"}