from sqlalchemy import create_engine # with help of create_engine we can create engine that connect to our database
from sqlalchemy.ext.declarative import declarative_base # declarative_base is used to create base class for our models
from sqlalchemy.orm import sessionmaker # sessionmaker is used to create session that will be used to interact with our database

DATABASE_URL = "sqlite:///./blog.db" # url of our database it cretes a data base where our data get stored

engine=create_engine(DATABASE_URL,connect_args={"check_same_thread": False})# check_same_thread=False is used to allow multiple threads to access the database

SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine) # SessionLocal is used to create a session that will be used to interact with our database
Base=declarative_base() # creates parent class 

def get_db(): 
    db=SessionLocal() # jo bhi session hoga wo db me aa jayega 
    try:
        yield db
    finally:
        db.close() # means jitni bhi operations kran h kro last me data bse cloase ke do whether it throw error or not 
