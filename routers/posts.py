#perform CRUD operation 

import schemas
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session # it provides session to perform CRUD operation 
from typing import List # as have to return large no of user s
from database import get_db # to connect with database 
import models ,schemas ,utils

router=APIRouter(prefix="/posts",tags=["Posts"]) # here we use the prefix to make routes short 

@router.post('/', response_model=schemas.PostOut) 
def create_post(
    post:schemas.PostCreate, # frontend se data ayega is form e 
    db:Session=Depends(get_db), # session to send to post model - it use to perform database operation 
    current_user:models.User=Depends(utils.get_current_user), # user ko identify krne ke liye 
):
    # logged in user ka info -
    new_post=models.Post(
        title=post.title,
        content=post.content,
        user_id=current_user.id, # logged in user ka id
    )
    db.add(new_post) # add to session 
    db.commit() # add permanently 
    db.refresh(new_post) # load generated id 
    return schemas.PostOut( # frontend receives these data 
      id=new_post.id,
      content=new_post.content,
      title=new_post.title,
      author=current_user.username,
      author_id=current_user.id,
    ) # new post return krte hain
    
# to display al the post to frontend 
@router.get("/",response_model=List[schemas.PostOut])
def get_posts(db:Session=Depends(get_db)): # we have to take session from db to show 
    posts=db.query(models.Post).all() # all posts which are in db will come here and then we return them all to frontend 
    return [
        schemas.PostOut( # for every single post  it validating 
            id=post.id,
            content=post.content,
            title=post.title,
            author=post.owner.username,
            author_id=post.user_id,
        ) for post in posts
    ]


# to update the posts-
@router.put("/{post_id}",response_model=schemas.PostOut) #we taking id as to know which post to update with 
def update_post(
    post_id:int,
    updated_post:schemas.PostCreate,
    db:Session=Depends(get_db),
    current_user:models.User=Depends(utils.get_current_user), # current user ko identify krne ke liye 
):
   # fetching post with id to update 
   post=db.query(models.Post).filter(models.Post.id==post_id).first() # we are fetching with post id data a jayega kisi post ka 
   # checking if post is there or not 
   if not post:
    raise HTTPException(status_code=404,detail="post not found ")
   # chekcing if user is owner or not 
   if post.user_id!=current_user.id:
    raise HTTPException(status_code=403,detail="you are not authorized to update this post ")
   
   post.title=updated_post.title
   post.content=updated_post.content # temporary these 2 updated 
   
   db.commit()  # to permament update it 
   db.refresh(post)
# return updated post to frontend 
   return schemas.PostOut(
    id=post.id,
    content=post.content,
    title=post.title,
    author=current_user.username,
    author_id=current_user.id,
   )

# to delete the post 
@router.delete("/{post_id}")  
def delete_post(
    post_id:int,
    db:Session=Depends(get_db),
    current_user:models.User=Depends(utils.get_current_user), # current user ko identify krne ke liye 
):
   # fetching post with id to update 
   post=db.query(models.Post).filter(models.Post.id==post_id).first() # we are fetching with post id data a jayega kisi post ka 
   # checking if post is there or not 
   if not post:
    raise HTTPException(status_code=404,detail="post not found ")
   # chekcing if user is owner or not 
   if post.user_id!=current_user.id:
    raise HTTPException(status_code=403,detail="you are not authorized to update this post ")
   
   db.delete(post)
   db.commit()  # to permament update it 
   
   return {"message": "Post deleted successfully"} 