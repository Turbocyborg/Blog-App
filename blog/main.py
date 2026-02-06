from fastapi import FastAPI, status, Response, HTTPException

from typing import List

from database import engine, SessionDep

from schemas import BlogCreate, BlogRead, UserCreate, UserRead

from models import Blog, BlogBase, SQLModel, User

from hashing import Hash

app = FastAPI()


@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)


# since we are creating something we should 201 status code
@app.post("/blog", status_code=status.HTTP_201_CREATED, tags=['Blog'])
def create(user_id: int, req: BlogBase, session: SessionDep):
    user=session.get(User,user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    db_blog = Blog.model_validate(req)
    db_blog.user_id = user_id

    session.add(db_blog)
    session.commit()
    session.refresh(db_blog)  # get generated ID back from DB
    return db_blog


@app.get("/blog", response_model=List[BlogRead], tags=['Blog'])
def read(session: SessionDep):
    from sqlmodel import select

    blogs = session.exec(select(Blog)).all()
    return blogs


@app.get("/blog/{id}", status_code=status.HTTP_200_OK, response_model=BlogRead, tags=['Blog'])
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


@app.delete("/blog/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=['Blog'])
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


@app.put("/blog/{id}", status_code=status.HTTP_202_ACCEPTED, tags=['Blog'])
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


@app.post("/user", response_model=UserRead, status_code=status.HTTP_201_CREATED, tags=['User'])
def create_user(req: UserCreate, session: SessionDep):
    new_user = User(
        name=req.name, email=req.email, hashed_password=Hash.hash_pwd(req.password)
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return new_user


@app.get("/user", response_model=List[UserRead], tags=['User'])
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


@app.get("/user/{id}", response_model=UserRead, tags=['User'])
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
