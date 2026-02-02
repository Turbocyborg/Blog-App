from sqlmodel import SQLModel, Field


class BlogBase(SQLModel):
    title: str
    body: str


class Blog(BlogBase, table=True):
    __tablename__ = "blog"

    id: int | None = Field(default=None, primary_key=True, index=True)


class UserBase(SQLModel):
    name: str
    email: str = Field(unique=True)

class User(UserBase, table=True):
    __tablename__ = "user"

    id: int | None = Field(default=None, primary_key=True)
    hashed_password: str
