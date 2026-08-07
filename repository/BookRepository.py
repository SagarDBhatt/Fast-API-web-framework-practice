from abc import ABC, abstractmethod
from typing import List
from entity.Books import Book

class BookRepository(ABC):
    @abstractmethod
    def getAllBooks(self) -> List[Book]:
        pass