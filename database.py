from sqlalchemy import create_engine #the factory that creates a DB engine — the main entry point for DB connections when using SQLAlchemy’s Core/ORM.
from sqlalchemy.orm import declarative_base
 #declarative_base() is used to create the base class for ORM models (tables). The model classes will inherit from this Base.

from sqlalchemy.orm import sessionmaker
# sessionmaker produces Session classes. A Session is the unit-of-work you use to query and persist ORM objects.It will create sessions per-request (or per-task) and close them when done. It means each request will require different session.

from dotenv import load_dotenv
import os

'''  
load_dotenv() , loads variables from a .env file into the enviornment so
os.getenv() can read them 

os is used to read those enviornment variables 

Q:- Where have we imported os.getenv()

'''

# Load environment variables
load_dotenv()

#Reads the .env file in the current working directory (if present) and loads the variables into os.environ.
# Q: Where have we imported os.environ?

# Read variables from .env
DB_SERVER = os.getenv("DB_SERVER")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

#Reads four environment variables. These hold secrets/connection info.

# Build connection string (for SQL Server + pyodbc)
connection_string = "sqlite:///./orders.db"


#create the engine 

engine = create_engine(connection_string)

# session maker

SessionLocal=sessionmaker(autocommit=False , autoflush=False , bind=engine)

# Base model class (used for all ORM models)
Base = declarative_base()

# Dependency for getting DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()