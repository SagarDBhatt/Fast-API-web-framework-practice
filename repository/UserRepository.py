from abc import ABC, abstractmethod
from entity.User import User
from typing import Optional

class UserRepo(ABC):
    
    @abstractmethod
    def get_all_users() -> list[User]:
        pass
    
    @abstractmethod
    def get_user_by_id(userId: int) -> Optional[User]:
        pass
    
    @abstractmethod
    def add_user(userObj: User) -> User:
        pass
    