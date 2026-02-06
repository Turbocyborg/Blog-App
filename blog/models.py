from sqlmodel import SQLModel, Field, Relationship
from typing import List


class UserBase(SQLModel):
    name: str
    email: str = Field(unique=True)

class User(UserBase, table=True):
    __tablename__ = "user"

    id: int | None = Field(default=None, primary_key=True)
    hashed_password: str

    blogs: List["Blog"] = Relationship(back_populates="user")
    
class BlogBase(SQLModel):
    title: str
    body: str


class Blog(BlogBase, table=True):
    __tablename__ = "blog"

    id: int | None = Field(default=None, primary_key=True, index=True)

    user_id: int | None = Field(default=None, foreign_key="user.id", index=True)
    user: User | None = Relationship(back_populates="blogs")