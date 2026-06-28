# all thing here  this is entry point , it starts App

from fastapi.middleware.cors import CORSMiddleware # middleware to handle cross origin requests 
from fastapi import FastAPI
import models 
import database 
# noww including router also from auth
from auth import router as auth_router

# as we have to create the table in the database we use create_all method and bind it with our database engine 
# crreate both tables  if already exist nothing happen
models.Base.metadata.create_all(bind=database.engine) 

app=FastAPI(title="Blog API") # start app

app.add_middleware( # CORS allow communication between frontend and backend 
    CORSMiddleware,
    allow_origins=["*"], # allow all websites ,specify frontend url
    allow_credentials=True, # as we are using cookies
    allow_methods=["*"], # all methods GET,POST,PUT,DELETE
    allow_headers=["*"], # all headers like authorization, content type 
)

# declaring router adds sign up ,login 
app.include_router(auth_router)
from routers import posts, users
app.include_router(posts.router) # add post route 
app.include_router(users.router) # add users route 


@app.get("/") # home page 
def root():
    return {"message":"Welcome to my blog API"}