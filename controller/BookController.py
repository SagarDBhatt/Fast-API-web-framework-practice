from typing import Optional, reveal_type
from service.BookService import BookService
from fastapi import APIRouter, Body, FastAPI, HTTPException, Depends, Path, Query
from entity.Books import Book
from DTO.BookCreationDTO import BookCreationDTO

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
    return service.get_books_byId_And_query(bookid=bookid, q=query)


@bookcontroller.post("/")
def create_add_book(bookPayload: Book = Body(...), service: BookService = Depends(getService)):
    addedBook = service.addBookToList(bookPayload)
    BookDtoObject = BookCreationDTO(bookTitle=addedBook.title, publishingDate=addedBook.publishDate)
    return BookDtoObject


@bookcontroller.put("/")
def updateBook(updatedBookPayload: Book = Body(...), service: BookService = Depends(getService)) -> BookCreationDTO:
    updatedBook = service.updateBook(updatedBookPayload)
    updatedBookDto = BookCreationDTO(bookTitle=updatedBook.title, publishingDate=updatedBook.publishDate)
    return updatedBookDto
    
    
    



