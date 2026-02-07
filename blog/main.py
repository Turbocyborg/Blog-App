from fastapi import FastAPI

from database import engine

from models import SQLModel

from router import blog, users

app = FastAPI()


@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

app.include_router(blog.router, tags=['Blogs'])

app.include_router(users.router, tags=['Users'])