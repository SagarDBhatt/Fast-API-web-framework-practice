from repository.BookRepositoryImpl import BookRepositoryImpl
from entity.Books import Book
from typing import Optional

class BookService():
    def __init__(self):
        self.repository = BookRepositoryImpl()
        
    def get_all_books(self) -> list[Book]:
        return self.repository.getAllBooks()
    
    def get_books_byId_And_query(self, bookid: int, q: Optional[str] = None) -> list[Book]:
        return self.repository.get_books_byId_And_query(bookid, q)
    
    def addBookToList(self, bookPayload: Book) -> Book:
        return self.repository.addBookToListRepo(bookPayload)
    
    def updateBook(self, updateBookPayload: Book) -> Book:
        return self.repository.updateBook(updateBookPayload)