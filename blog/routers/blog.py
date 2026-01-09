

from fastapi import APIRouter
from .. import schemas,database,model,oauth2
from typing import List
from fastapi import Depends,status
from sqlalchemy.orm import Session
from ..repository import blog
router=APIRouter(tags=['blogs'],
                 prefix='/blog')


@router.post('/', status_code=status.HTTP_201_CREATED,)
def create(request: schemas.Blog, db: Session = Depends(database.get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):
    return blog.create(request,db)


@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT,)
def destroy(id: int, db: Session = Depends(database.get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):
    return blog.destroy(id,db)


@router.put('/{id}', status_code=status.HTTP_202_ACCEPTED,)
def update(id: int, request: schemas.Blog, db: Session = Depends(database.get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):
   return blog.update(id,request,db)


@router.get("/", response_model=List[schemas.showBlog],)
def retrieve(db: Session = Depends(database.get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):
    return blog.get_all(db)


@router.get("/{id}", response_model=schemas.showBlog,)
def show(id: int, db: Session = Depends(database.get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):
    return blog.show(id,db)

