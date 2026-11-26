from uuid import UUID
from fastapi import Depends
from repository.UserRepositoryImpl import UserRepoImpl
from entity.User import User
from typing import Optional
from DTO.UserRequestDTO import UserRequest

class UserServ():
    def __init__(self):
        self.repo=UserRepoImpl()
    
    def get_all_users(self):
        return self.repo.get_all_users()
    
    def get_user_by_id(self, userId: UUID) ->  Optional[User]:
        return self.repo.get_user_by_id(userId)
    
    def add_user(self, user:UserRequest):
        return self.repo.add_user(user)
    