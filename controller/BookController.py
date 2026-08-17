from typing import Optional, reveal_type
from service.BookService import BookService
from fastapi import APIRouter, FastAPI, HTTPException, Depends, Path, Query

bookcontroller = APIRouter(prefix="/books/v1")

def getService():
    return BookService()

@bookcontroller.get("/")
def getAllBooks(service: BookService = Depends(getService)):
    return service.get_all_books()


@bookcontroller.get("/{bookid}")
def getBookById(bookid:int = Path(...,title="Book Id", gt=0), 
                query : Optional[str] = Query(None, title="Optional query", min_length=3, max_length=20, pattern="^[a-zA-z ]+$"),
                service: BookService = Depends(getService)):
    return service.get_all_books()
    
    



