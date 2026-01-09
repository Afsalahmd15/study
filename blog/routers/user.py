from fastapi import APIRouter,Depends,status,HTTPException
from ..repository import user
from .. import model,database,hashing,schemas
from sqlalchemy.orm import Session
router=APIRouter(
    tags=['users'],
    prefix='/user')

@router.post('/', status_code=status.HTTP_201_CREATED, response_model=schemas.ShowUser,)
def create_user(request: schemas.User, db: Session = Depends(database.get_db)):
   return user.create(request,db)


@router.get("/{id}", response_model=schemas.ShowUser,)
def get_user(id, db: Session = Depends(database.get_db)):
    return user.show(id,db)
