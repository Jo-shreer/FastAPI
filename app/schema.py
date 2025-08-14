
from pydantic import BaseModel;


class AuthorBase(BaseModel):
    name: str

class AuthorCreate(BaseModel):
    pass

class Author(AuthorBase):
    id: int
    class Config:
        orm_mode = True

class Book(BaseModel):
    id : int
    Title : str
    Author_name: Author

class BookCreate(BaseModel):
     Title : str
     Author_name: Author
     class Config:
        orm_mode = True