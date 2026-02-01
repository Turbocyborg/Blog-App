from fastapi import FastAPI, status, Response, HTTPException

from database import engine, SessionDep

from schemas import Base

from models import Blog, BlogBase, SQLModel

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


@app.get("/blog")
def read(session: SessionDep):
    from sqlmodel import select

    blogs = session.exec(select(Blog)).all()
    return blogs


@app.get("/blog/{id}", status_code=status.HTTP_201_CREATED)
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
    return {"ok": True}


@app.put("/blog/{id}", status_code=status.HTTP_202_ACCEPTED)
def update(id, req: Base, session: SessionDep):
    blogs = session.get(Blog, id)
    if not blogs:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found"
        )
    blogs.title = req.title
    blogs.body = req.body

    session.commit()
    session.refresh(blogs)

    return blogs
