from fastapi import APIRouter, status, HTTPException, Response
from database import SessionDep
from typing import List
from schemas import BlogRead, BlogCreate
from models import Blog, BlogBase, User

router = APIRouter(
    prefix="/blog",
    tags=['Blog']
)


# since we are creating something we should 201 status code
@router.post("/", status_code=status.HTTP_201_CREATED)
def create(user_id: int, req: BlogBase, session: SessionDep):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )

    db_blog = Blog.model_validate(req)
    db_blog.user_id = user_id

    session.add(db_blog)
    session.commit()
    session.refresh(db_blog)  # get generated ID back from DB
    return db_blog


@router.get("/", response_model=List[BlogRead])
def read(session: SessionDep):
    from sqlmodel import select

    blogs = session.exec(select(Blog)).all()
    return blogs


@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=BlogRead)
def read_by_id(id, response: Response, session: SessionDep):
    # from sqlmodel import select
    # blog = session.exec(select(Blog).where(Blog.id==id)).first()
    blog = session.get(Blog, id)
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"blog with id: {id} not found",
        )
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"detail":"blog with {id} not found"}
    return blog


@router.put("/{id}", status_code=status.HTTP_202_ACCEPTED)
def update(id, req: BlogCreate, session: SessionDep):
    blogs = session.get(Blog, id)
    if not blogs:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found"
        )
    # blogs.title = req.title
    # blogs.body = req.body
    blogs.sqlmodel_update(req)

    session.commit()
    session.refresh(blogs)

    return blogs


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def remove(id, session: SessionDep):
    blog = session.get(Blog, id)
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id: {id} not found",
        )
    session.delete(blog)
    session.commit()
    return status.HTTP_204_NO_CONTENT
