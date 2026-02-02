from fastapi import FastAPI, status, Response, HTTPException

from typing import List

from database import engine, SessionDep

from schemas import BlogCreate, BlogRead, UserCreate, UserRead

from models import Blog, BlogBase, SQLModel, UserBase, User

from hashing import hash_password

app = FastAPI()


@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)


# since we are creating something we should 201 status code
@app.post("/blog", status_code=status.HTTP_201_CREATED)
def create(req: BlogBase, session: SessionDep):
    db_blog = Blog.model_validate(req)

    session.add(db_blog)
    session.commit()
    session.refresh(db_blog)  # get generated ID back from DB
    return db_blog


@app.get("/blog", response_model=List[BlogRead])
def read(session: SessionDep):
    from sqlmodel import select

    blogs = session.exec(select(Blog)).all()
    return blogs


@app.get("/blog/{id}", status_code=status.HTTP_200_OK, response_model=BlogRead)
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


@app.delete("/blog/{id}", status_code=status.HTTP_204_NO_CONTENT)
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


@app.put("/blog/{id}", status_code=status.HTTP_202_ACCEPTED)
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


@app.post("/user", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(req: UserCreate, session: SessionDep):
    
    new_user = User(
                    name=req.name,
                    email=req.email,
                    hashed_password=req.password
                    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return new_user
