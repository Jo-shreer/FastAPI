from fastapi import APIRouter, Depends
from . import models, schema, database 
from sqlalchemy.orm import Session

router = APIRouter()
getdb = database.get_db

@router.post("/authors")
def createAuthor(author: schema.AuthorBase, db: Session = Depends(getdb)):
    db_author = models.Author(name = author.name)
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author
