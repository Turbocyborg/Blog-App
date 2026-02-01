from pydantic import BaseModel

class Base(BaseModel):
    title:str
    body:str