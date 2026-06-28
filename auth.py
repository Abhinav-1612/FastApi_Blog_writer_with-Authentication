# here we do sign up and login things 
# this handles signup , login and jwt 

from fastapi.openapi import models
from fastapi import APIRouter,Depends,HTTPException  # apirouter used to grpu all reated api 
from fastapi.security import OAuth2PasswordRequestForm # to handle login request 

from sqlalchemy.orm import Session  # used to define session 
from database import get_db # used to get database  
import schemas,database,utils,models # import our other files here 
from werkzeug.security import generate_password_hash,check_password_hash #used to hide password while loading in db 

router=APIRouter(tags=['Authentication']) # here we use router to group all our authentication related endpoints

#router of sign up
@router.post("/signup",response_model=schemas.UserOut)  # suing the schema of userout we created earlier 
def signup(user:schemas.UserCreate,db:Session=Depends(get_db)): # as in request user data type is userCreate which is from schemas.py file and depends on get_db function to get the database session  
    existing_user=db.query(models.User).filter(models.User.email==user.email).first() # if email matching then true else false 
    if existing_user:
        raise HTTPException(status_code=400,detail="User already exists")

  # to store password as hased form in db to maintan privacy 
    hashed_password=generate_password_hash(user.password) # used to hash password 
   # if user not existing then create new user 
    new_user=models.User(
        username=user.username,
        email=user.email,
        password=hashed_password
    )

    # addign new user in db now 
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user # we returning new user as we get id from the db


# now creating router for login 
@router.post("/login/")   
def login(user:schemas.UserLogin,db:Session=Depends(get_db)):
    #matchinf with eamill
    db_user=db.query(models.User).filter(models.User.email==user.email).first() # usign first as we don want to compare with all data # if email matching then true else false 
    if not db_user:
        raise HTTPException(status_code=400,detail="Invalid user or password")

    if not check_password_hash(db_user.password,user.password): # comparing both passwords in db and one which is enterd by user 
        raise HTTPException(status_code=400,detail="Invalid user or password") 

     # now generating the token using jwt 
    token =utils.create_token(db_user.id) # creates token with id 
    return {
        "access_token":token, # sending token to frontend 
        "token_type":"bearer", # how to send the token it tell to frontend  toek should send in authorization method 
        "user":{"id":db_user.id,"username":db_user.username},
        
    }  # so here both happens token genearte also user login 
    # but why we generating tokens?
    # we genrate token because we want to secure our data from  unauthorized access
    # and also  token is like identity card once logged in , server donts ask again and agin emial , pass , becuase it gives u token 
    

        

        