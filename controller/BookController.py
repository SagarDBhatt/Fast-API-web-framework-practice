from service.BookService import BookService
from fastapi import APIRouter, FastAPI, HTTPException, Depends

bookcontroller = APIRouter(prefix="/books/v1")

def getService():
    return BookService()

@bookcontroller.get("/")
def getAllBooks(service: BookService = Depends(getService)):
    return service.get_all_books()



