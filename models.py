# have only 2 models/tables  users and post

from sqlalchemy import Column, Integer, String,ForeignKey
from database import Base # Base is the class that will be used to create our models we imported from database.py file
from sqlalchemy.orm import relationship # to link tables


class User(Base):
    __tablename__='users'
    id=Column(Integer,primary_key=True,index=True) # we use index for fast searching 
    username=Column(String,unique=True,index=True) # as username must be unique and also it may be used for searching so used index 
    email=Column(String,unique=True,index=True)
    password=Column(String)

    # relationship is defined here  user can have multiple posts
    # one user can have multiple post  
    post=relationship("Post", back_populates="owner")# here we use backpopulates to refer back to the owner

class Post(Base): # 2nd table 
    __tablename__='posts'
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String)
    content=Column(String)
    user_id=Column(Integer,ForeignKey("users.id")) # this is the foreign key to link the post to the user .it linking to the users table's id column

    owner=relationship("User",back_populates="post") 
    # so now our both tables col get linked together so when we retrive or query from one table we can fetch data from the other table also  