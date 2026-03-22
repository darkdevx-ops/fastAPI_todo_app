from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, String, Integer, DateTime, Enum
from sqlalchemy.sql import func
from datetime import datetime
import enum


Base = declarative_base()

class TaskStatus(enum.Enum):
  pending = "pending"
  completed = "completed"

class Task(Base):

  __tablename__ = "todo"
  id = Column(Integer, primary_key=True, index=True)
  task = Column(String, nullable=False)
  description = Column(String)
  status = Column(Enum(TaskStatus), default=TaskStatus.pending, nullable= False)
  created_at = Column(DateTime(timezone=True), default=datetime.utcnow, nullable= False)
  updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=func.now(), nullable= False)
  deleted_at = Column(DateTime(timezone=True), nullable=True)

  

  