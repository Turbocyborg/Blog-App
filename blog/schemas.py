from pydantic import BaseModel


class BlogCreate(BaseModel):
    title: str
    body: str


class BlogRead(BaseModel):
    # id:int
    title: str
    body:str

    model_config = {"from_attributes": True}
