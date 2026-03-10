from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, INTEGER, String


Base = declarative_base()



class Task(Base):

  __tablename__ = "todo"
  id = Column(INTEGER, primary_key=True, index=True)
  task = Column(String)
  description = Column(String)
  status = Column(String)

  