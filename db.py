from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DB_URI")

engine = create_engine(DATABASE_URL)

sessionLocal = sessionmaker(autoflush=False, autocommit = False, bind = engine )