from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
import db_model
from db import sessionLocal, engine
from model import  TaskCreate, TaskUpdate, TaskResponse
from datetime import datetime, timedelta, timezone
from apscheduler.schedulers.background import BackgroundScheduler

db_model.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/tasks/", response_model=list[TaskResponse])
def get_all_tasks(db: Session = Depends(get_db)):
    tasks = db.query(db_model.Task).filter(db_model.Task.deleted_at == None).all()
    # return tasks
    if tasks:
        return tasks
    return JSONResponse(content={"message": "No tasks found"}, status_code=200)


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task_by_id(task_id: int, db: Session = Depends(get_db)):
    task = db.query(db_model.Task).filter(db_model.Task.id == task_id, db_model.Task.deleted_at == None).first()
    if task:
        return task
    return {"error": "Task not found"}
    
@app.post("/tasks/", response_model=TaskResponse)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = db_model.Task(**task.model_dump(exclude_unset=True))
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    db_task = db.query(db_model.Task).filter(db_model.Task.id == task_id, db_model.Task.deleted_at == None).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    for field, value in task.model_dump(exclude_unset=True).items():
        setattr(db_task, field, value)
    db.commit()
    db.refresh(db_task)
    return db_task

@app.put("/tasks/{task_id}/task-completed", response_model=TaskResponse)
def mark_task_completed(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(db_model.Task).filter(db_model.Task.id == task_id, db_model.Task.deleted_at == None).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    db_task.status=db_model.TaskStatus.completed
    db.commit()
    db.refresh(db_task)
    return db_task

@app.delete("/tasks/{task_id}", response_model=TaskResponse)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(db_model.Task).filter(db_model.Task.id == task_id, db_model.Task.deleted_at == None).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    db_task.deleted_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(db_task)
    return db_task

@app.delete("/tasks/{task_id}/permanent", response_model=TaskResponse)
def delete_task_permanent(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(db_model.Task).filter(db_model.Task.id == task_id, db_model.Task.deleted_at != None).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(db_task)
    db.commit()
    return db_task

@app.get("/trash/", response_model=list[TaskResponse])
def get_all_deletedTasks(db: Session = Depends(get_db)):
    tasks = db.query(db_model.Task).filter(db_model.Task.deleted_at != None).all()
    if tasks:
        return tasks
    return JSONResponse(content={"message": "No tasks found"}, status_code=200)

@app.put("/tasks/{task_id}/restore", response_model=TaskResponse)
def restore_task(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(db_model.Task).filter(db_model.Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    if (db_task.deleted_at == None):
        raise HTTPException(status_code=400, detail="Task is active")
    db_task.deleted_at = None
    db.commit()
    db.refresh(db_task)
    return db_task


def delete_expired_tasks():
    db = next(get_db())
    try:
        expiry = datetime.now(datetime.timezone.utc) - timedelta(days=7)
        db.query(db_model.Task).filter(db_model.Task.deleted_at != None, db_model.Task.deleted_at < expiry).delete(synchronize_session=False)
        db.commit()
        print(f"[Scheduler] Expired tasks deleted at {datetime.now()}")
    finally:
        db.close()

scheduler = BackgroundScheduler()
scheduler.add_job(delete_expired_tasks, 'interval', days=1)  # run daily
scheduler.start()