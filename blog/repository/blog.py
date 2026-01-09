from sqlalchemy.orm import Session
from .. import schemas
from .. import model
from fastapi import HTTPException,status
def get_all(db:Session):
    blogs=db.query(model.Blog).all()
    return blogs

def create(request:schemas.Blog,db:Session):
    new_blog = model.Blog(
        title=request.title,
        body=request.body,
        user_id=1
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def destroy(id:int,db:Session):
     blog = db.query(model.Blog).filter(model.Blog.id == id).first()
     if not blog:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="blog not found"
        )
        db.delete(blog)
        db.commit()
     return 'done'
def update(id:int,request:schemas.Blog,db:Session):
    blog = db.query(model.Blog).filter(model.Blog.id == id).first()
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"blog with id {id} is not found"
        )

    blog.title = request.title
    blog.body = request.body
    db.commit()
    db.refresh(blog)
    return {"message": "blog updated"}
def show(id:int,db:Session):
    blog = db.query(model.Blog).filter(model.Blog.id == id).first()
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"blog with the id {id} is not available"
        )
    return blog