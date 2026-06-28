# schemas used to validate data coming from frontend 

from pydantic import BaseModel


# at first users comes to webite to create account 
class UserCreate(BaseModel): # incoming data should have all three things 
    username:str
    email:str
    password:str


# now for login 
class UserLogin(BaseModel):
    email:str
    password:str

class UserOut(BaseModel): # here only if user comes to login then data first go to database and check if the user exists or not if exists then its data is matched up 
    id:int
    email:str
    username:str

    class Config:
        orm_mode=True  # used to directly return the orm model from here only 



class PostCreate(BaseModel):
    title:str
    content:str # all these are coming from frantend which we need to validate 


# all data reated to post send to frontend 
class PostOut(BaseModel):
    id:int
    title:str
    content:str
    author:str 
    author_id:int  # numeric user id for ownership check on frontend

    class Config: # to easily return the orm model 
        orm_mode=True

