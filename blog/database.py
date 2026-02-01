from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, create_engine

sqlite_file_name="blog.db"

sqlite_url = 'sqlite:///./{sqlite_file_name}'

#check_same_thread=False is only needed for SQLite for usage of connection in different threads
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})


# def create_db_and_tables():
# SQLModel.metadata.create_all(engine)

def get_session():
    session = Session(engine)
    yield session

SessionDep = Annotated[Session, Depends(get_session)]