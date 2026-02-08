from fastapi import FastAPI

from database import engine

from models import SQLModel

from router import blog, users, authentication

app = FastAPI()


@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

app.include_router(authentication.router)

app.include_router(blog.router, tags=['Blog'])

app.include_router(users.router, tags=['User'])