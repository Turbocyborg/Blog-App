from pydantic import BaseModel, Field
from typing import List


class BlogCreate(BaseModel):
    title: str
    body: str
    # user_id: int
    model_config = {"from_attributes": True}


class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class UserRead(BaseModel):
    id: int
    name: str
    email: str
    model_config = {"from_attributes": True}

class UserReadWithBlog(UserRead):
    blogs: List[BlogCreate] = []
    
class BlogRead(BaseModel):
    id:int
    title: str
    body: str
    creator: UserRead | None = Field(validation_alias="user")

    model_config = {"from_attributes": True}

class Login(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None