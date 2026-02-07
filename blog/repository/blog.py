from models import BlogBase, User, Blog
from database import SessionDep
from fastapi import HTTPException, status, Response
from schemas import BlogCreate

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

def read(session: SessionDep):
    from sqlmodel import select

    blogs = session.exec(select(Blog)).all()
    return blogs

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

def update(id, req: BlogCreate, session: SessionDep):
    blogs = session.get(Blog, id)
    if not blogs:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} not found"
        )
    # blogs.title = req.title
    # blogs.body = req.body
    blogs.sqlmodel_update(req)

    session.commit()
    session.refresh(blogs)

    return blogs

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
