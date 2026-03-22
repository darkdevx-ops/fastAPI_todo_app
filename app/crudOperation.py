from app.db_model import Task, TaskStatus
from fastapi import HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.db import sessionLocal
from datetime import timezone, datetime, timedelta
from app.model import  TaskCreate, TaskUpdate

def getAll(db : Session):
  tasks = db.query(Task).filter(Task.deleted_at == None).all()
    # return tasks
  if tasks:
    return tasks
  return JSONResponse(content={"message": "No tasks found"}, status_code=200)

def createTask(task : TaskCreate, db : Session):
  db_task = Task(**task.model_dump(exclude_unset=True))
  db.add(db_task)
  db.commit()
  db.refresh(db_task)
  return db_task

def deleteTask(task_id : int, db : Session):
  db_task = db.query(Task).filter(Task.id == task_id, Task.deleted_at == None).first()
  if not db_task:
      raise HTTPException(status_code=404, detail="Task not found")
  db_task.deleted_at = datetime.now(timezone.utc)
  db.commit()
  db.refresh(db_task)
  return db_task

def updateTask(task_id : int, task : TaskUpdate, db: Session):
  db_task = db.query(Task).filter(Task.id == task_id, Task.deleted_at == None).first()
  if not db_task:
    raise HTTPException(status_code=404, detail="Task not found")
  for field, value in task.model_dump(exclude_unset=True).items():
    setattr(db_task, field, value)
  db.commit()
  db.refresh(db_task)
  return db_task

def getTaskByID(task_id : int, db : Session):
  task = db.query(Task).filter(Task.id == task_id, Task.deleted_at == None).first()
  if task:
    return task
  return {"error": "Task not found"}

def markTaskCompleted(task_id : int, db : Session):
  db_task = db.query(Task).filter(Task.id == task_id, Task.deleted_at == None).first()
  if not db_task:
    raise HTTPException(status_code=404, detail="Task not found")
  db_task.status=TaskStatus.completed
  db.commit()
  db.refresh(db_task)
  return db_task

def getDeletedTask(db : Session):
  tasks = db.query(Task).filter(Task.deleted_at != None).all()
  if tasks:
    return tasks
  return JSONResponse(content={"message": "No tasks found"}, status_code=200)

def restoreDeletedTask(task_id : int, db : Session):
  db_task = db.query(Task).filter(Task.id == task_id).first()
  if not db_task:
    raise HTTPException(status_code=404, detail="Task not found")
  if (db_task.deleted_at == None):
    raise HTTPException(status_code=400, detail="Task is active")
  db_task.deleted_at = None
  db.commit()
  db.refresh(db_task)
  return db_task

def deleteTaskPermanently(task_id : int, db : Session):
  db_task = db.query(Task).filter(Task.id == task_id, Task.deleted_at != None).first()
  if not db_task:
    raise HTTPException(status_code=404, detail="Task not found")
  db.delete(db_task)
  db.commit()
  return db_task

def clearTrash():
  db = sessionLocal()
  try:
    expiry = datetime.now(timezone.utc) - timedelta(days=7)
    db.query(Task).filter(Task.deleted_at != None, Task.deleted_at < expiry).delete(synchronize_session=False)
    db.commit()
    print(f"[Scheduler] Expired tasks deleted at {datetime.now()}")
  finally:
    db.close()

