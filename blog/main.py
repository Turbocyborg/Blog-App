from fastapi import FastAPI

from database import engine, SessionDep

from models import Blog,BlogBase, SQLModel

app = FastAPI()

@app.on_event('startup')
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.post('/blog')
def create(req: BlogBase, session: SessionDep):
    
    db_blog = Blog.model_validate(req)

    session.add(db_blog)
    session.commit()
    session.refresh(db_blog)#get generated ID back from DB
    return db_blog

@app.get('/blog')
def read(session: SessionDep):
    from sqlmodel import select
    blogs = session.exec(select(Blog)).all()
    return blogs

@app.get('/blog/{id}')
def read_by_id(id, session: SessionDep):
    from sqlmodel import select
    blog = session.exec(select(Blog).where(Blog.id == id))
    return blog.first()