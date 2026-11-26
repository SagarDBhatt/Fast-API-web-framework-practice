from ast import Not
from repository.BookRepository import BookRepository
from entity.Books import Book
from typing import Optional

class BookRepositoryImpl(BookRepository):
    
    listOfBooks: list[Book] = [Book(bookId=1, title="book1", publishDate="2026/07/23")
                                   ,Book(bookId=2, title="book2", publishDate="2026/07/24")
                                   ,Book(bookId=3, title="book3", publishDate="2026/07/25")
                                   ,Book(bookId=4, title="book4", publishDate="2026/07/26")]
    
    def getAllBooks(self) -> list[Book]:
        return self.listOfBooks
    
    def get_books_byId_And_query(self, bookid: int, q: Optional[str] = None) -> list[Book]:
        allBooks = self.listOfBooks
        filteredBooks = [book for book in allBooks if book.bookId == bookid]
        
        if q is not None and filteredBooks is not None:
            filteredBooks2 = [b for b in filteredBooks if q in b.title]
            
        return filteredBooks2
    
    def addBookToListRepo(self, bookPayload: Book) -> Book:
        self.listOfBooks.append(bookPayload)
        return bookPayload
    
    def updateBook(self, updateBookPayload: Book) -> Book:
        for book in self.listOfBooks:
            if book.bookId == updateBookPayload.bookId:
                book.title = updateBookPayload.title
                book.publishDate = updateBookPayload.publishDate
                return book
        