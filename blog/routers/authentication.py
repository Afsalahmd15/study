from .. import schemas,database,model
from fastapi.security import OAuth2PasswordRequestForm 
from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException,status
from .. import hashing,token


from fastapi import APIRouter

router=APIRouter(tags=['Login'])
@router.post('/login')
def login(request:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):
    user=db.query(model.User).filter(model.User.email==request.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"invalid credentials"
        )
    if not hashing.verify_password(request.password,user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"incorrect passowrd"
        )
    

    access_token = token.create_access_token(data={"sub": user.email})
    return {"access_token":access_token,"token_type":"bearer"}