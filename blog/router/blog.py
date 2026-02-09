from fastapi import APIRouter, status, Response, Depends
from database import SessionDep
from typing import List, Annotated
from schemas import BlogRead, BlogCreate, UserRead
from models import BlogBase
from repository import blog
from oauth2 import get_current_user

router = APIRouter(
    prefix="/blog",
    tags=['Blog']
)


# since we are creating something we should 201 status code
@router.post("/", status_code=status.HTTP_201_CREATED)
def create(user_id: int, req: BlogBase, session: SessionDep,  get_curr_user: UserRead = Depends(get_current_user)):
    return blog.create(user_id, req, session)


@router.get("/", response_model=List[BlogRead])
def read(session: SessionDep, get_curr_user: UserRead = Depends(get_current_user)):
    return blog.read(session)


@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=BlogRead)
def read_by_id(id, response: Response, session: SessionDep,  get_curr_user: UserRead = Depends(get_current_user)):
    return blog.read_by_id(id, response, session)


@router.put("/{id}", status_code=status.HTTP_202_ACCEPTED)
def update(id, req: BlogCreate, session: SessionDep,  get_curr_user: UserRead = Depends(get_current_user)):
    return blog.update(id, req, session)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def remove(id, session: SessionDep,  get_curr_user: UserRead = Depends(get_current_user)):
    return blog.remove(id, session)
