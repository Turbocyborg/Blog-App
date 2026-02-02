from pydantic import BaseModel


class BlogCreate(BaseModel):
    title: str
    body: str


class BlogRead(BaseModel):
    # id:int
    title: str
    body: str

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
