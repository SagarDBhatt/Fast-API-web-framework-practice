from repository.BookRepository import BookRepository
from entity.Books import Book

class BookRepositoryImpl(BookRepository):
    
    def getAllBooks(self) -> list[Book]:
        listOfBooks: list[Book] = [Book(bookId=1, title="book1", publishDate="2026/07/23")
                                   ,Book(bookId=2, title="book2", publishDate="2026/07/24")
                                   ,Book(bookId=3, title="book3", publishDate="2026/07/25")
                                   ,Book(bookId=4, title="book4", publishDate="2026/07/26")]
        return listOfBooks
        