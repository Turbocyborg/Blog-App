from fastapi import APIRouter, status, HTTPException
from schemas import UserCreate, UserRead, UserReadWithBlog
from database import SessionDep
from models import User
from hashing import Hash
from typing import List
from repository import user

router = APIRouter(
    prefix="/user",
    tags=["User"]
)

@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(req: UserCreate, session: SessionDep):
    return user.create_user(req, session)


@router.get("/", response_model=List[UserReadWithBlog])
def show_user(session: SessionDep):
    return user.show_user(session)


@router.get("/{id}", response_model=UserReadWithBlog)
def user_by_id(id, session: SessionDep):
    return user.user_by_id(id, session)
