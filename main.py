from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

@app.get('/')
def index(limit=10,published: bool = True, sort: Optional[str] = None):
    #only get 10 published blogs
    if published:
        return {"data": f'{limit} published blogs from db'}
    else:
        return {"data": f'{limit} blogs from db'}

@app.get('/blog/unpublished')
def unpublished():
    return {"data":"all unpublished blogs"}

@app.get('/blog/{id}')
def show(id: int):
    #fetch blog with id = id
    return {"data":id}

@app.get('/blog/{id}/comments')
def comments(id: int):
    #fetch comments of blog with id = id
    return {"data":{"1","2"}}


class Blog(BaseModel):
    title:str
    body:str
    published:Optional[bool]

#req is sent from client to API

@app.post('/blog')
def create_blog(request: Blog):
    return {"data": f"Blog is created with title {request.title}"}