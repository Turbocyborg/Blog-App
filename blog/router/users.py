from fastapi import APIRouter, status, HTTPException
from schemas import UserCreate, UserRead
from database import SessionDep
from models import User
from hashing import Hash
from typing import List

router = APIRouter(
    prefix="/user",
    tags=["User"]
)

@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(req: UserCreate, session: SessionDep):
    new_user = User( name=req.name, email=req.email, hashed_password=Hash.hash_pwd(req.password) )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return new_user


@router.get("/", response_model=List[UserRead])
def show_user(session: SessionDep):
    from sqlmodel import select

    users = session.exec(select(User)).all()
    if not users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unable to find the user with id: {id}",
        )

    # users=session.get(User, id) for show by id
    return users


@router.get("/{id}", response_model=UserRead)
def user_by_id(id, session: SessionDep):
    # from sqlmodel import select

    # users=session.exec(select(User).where(User.id==id)).first()

    users = session.get(User, id)

    if not users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unable to find the user with id: {id}",
        )
    return users
