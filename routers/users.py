#here we show all users to frontend 
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session 
from typing import List # as have to return large no of user s
from database import get_db
import models ,schemas ,utils

# create api endpoint to see users 
router=APIRouter(prefix="/users",tags=['Users'])


# endpoint to get all users
@router.get("/",response_model=list[schemas.UserOut]) # sending response to frontend 
def get_users(db:Session=Depends(get_db)):  # write query SELECT * FROM USERS 
    # returning all users from db 
    return db.query(models.User).all()
  

