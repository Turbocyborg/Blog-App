from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from schemas import Login, Token
from models import User
from database import SessionDep
from hashing import Hash
from tokens import create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES
from datetime import timedelta

router = APIRouter()

@router.post('/login', tags=['Authentication'])
def login(session: SessionDep, req: OAuth2PasswordRequestForm = Depends()):
    from sqlmodel import select

    user = session.exec(select(User).where(User.email == req.username)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Invalid Credentials")
    if not Hash.verify(req.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Incorrect Password")
    
    #generate jwt token and return it
    access_token = create_access_token(
        data={"sub": user.email}
    )
    return Token(access_token=access_token, token_type="bearer")