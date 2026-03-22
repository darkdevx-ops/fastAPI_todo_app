from pydantic import BaseModel
from datetime import datetime
from app.db_model import TaskStatus
from typing import Optional

class Task(BaseModel):
    task: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.pending

class TaskCreate(Task):
    pass
    
class TaskUpdate(BaseModel):
    task: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None

class TaskResponse(Task):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None

    class Config:
        from_attributes = True