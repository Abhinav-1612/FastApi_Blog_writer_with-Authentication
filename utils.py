# all languages which are going to import import here
# instead of writiing jwt code repeatedly we write once here 

from jose import jwt,JWTError # used to encode and decode with all the error 
from fastapi import Depends, HTTPException # depend used to inject dependency 
from fastapi.security import OAuth2PasswordBearer # this is used for reading authorization header 
# usin
from sqlalchemy.orm import Session # as we need the database things here also 

import models 
from database import get_db # to connect with database 

SECRET_KEY="technology" # key used to sign the token 
ALGORITHM="HS256" # as we are using jwt  , it is algorithm used to sign jwt 

oauth2_scheme=OAuth2PasswordBearer(tokenUrl='login') # token url is the endpoint where we will get the token 

#function in which we know who is current user and return token  
def create_token(user_id:int): 
    return jwt.encode({"user_id":user_id},SECRET_KEY,algorithm=ALGORITHM) # here when users logs in we store user id and use this to identify user later on  also here we are encoding the user id and later will decode  

# fun to fetch current user
def get_current_user(token:str= Depends(oauth2_scheme),db:Session=Depends(get_db)): # as user login a token get generated and 2nd is its db session token 
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM]) # as we give token it decoded using algorithm and we can get the user id from the payload
        user_id:int=payload.get("user_id") # user id k based pe jo logged in user h use fetch kro 
        if user_id is None:
            raise HTTPException(status_code=401,detail="invalid token")

        # assigning user
        user=db.query(models.User).filter(models.User.id==user_id).first() # jo user id aaya h wihs based pe db me query lgake user ko fetch krkr laayegi
        if user is None:
            raise HTTPException(status_code=401,detail="user Not found")
        return user    # if alright

    except JWTError as e:
        raise HTTPException(status_code=401,detail="invalid token")

        