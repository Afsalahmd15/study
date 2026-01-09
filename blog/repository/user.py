from sqlalchemy.orm import Session
from .. import schemas,model,hashing
from fastapi import HTTPException,status
def create(request:schemas.User,db:Session):
     hashed_password = hashing.hash_password(request.password)

     new_user = model.User(
        name=request.name,
        email=request.email,
        password=hashed_password
     )

     db.add(new_user)
     db.commit()
     db.refresh(new_user)
     return new_user
def show(id:int,db:Session):
     user = db.query(model.User).filter(model.User.id == id).first()
     if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"user not found with the id {id} "
        )
     return user