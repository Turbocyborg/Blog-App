from sqlmodel import SQLModel, Field

class BlogBase(SQLModel):
    title: str
    body: str

class Blog(BlogBase, table=True):
    id: int | None = Field(default=None, primary_key=True)