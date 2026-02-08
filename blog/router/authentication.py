from fastapi import APIRouter, HTTPException, status
from schemas import Login
from models import User
from database import SessionDep
from hashing import Hash

router = APIRouter()

@router.post('/login', tags=['Authentication'])
def login(req: Login, session: SessionDep):
    from sqlmodel import select

    user = session.exec(select(User).where(User.email == req.username)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Invalid Credentials")
    if not Hash.verify(user.hashed_password, req.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Incorrect Password")
    
    #generatee jwt token and return it
    return user