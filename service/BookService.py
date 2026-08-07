from repository.BookRepositoryImpl import BookRepositoryImpl
from entity.Books import Book

class BookService():
    def __init__(self):
        self.repository = BookRepositoryImpl()
        
    def get_all_books(self) -> list[Book]:
        return self.repository.getAllBooks()