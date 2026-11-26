from typing import Optional, override
from repository.UserRepository import UserRepo
from entity.User import User
from uuid import UUID, uuid4
from DTO.UserRequestDTO import UserRequest

class UserRepoImpl(UserRepo):
    
    user1 = User(userId=uuid4(), userName= "Sagar", userEmail="a@b.com", userPhoneNumber="1234512345")
    user2 = User(userId=uuid4(), userName= "Ben", userEmail="b@b.com", userPhoneNumber="1234512345")
    user3 = User(userId=uuid4(), userName= "Frederico", userEmail="c@b.com", userPhoneNumber="1234512345")
    user4 = User(userId=uuid4(), userName= "Chris", userEmail="d@b.com", userPhoneNumber="1234512345")
    
    userList: list[User] = list[User]()
    userList.extend([user1, user2, user3, user4])
    
    @override
    def get_all_users(self) -> list[User]:
        return self.userList
    
    @override
    def get_user_by_id(self, userId: UUID) -> Optional[User]:
        for user in self.userList:
            if user.userId == userId:
                return user
        return None
    
    @override
    def add_user(self, userObj: UserRequest) -> User:
        user = User(userId=uuid4(), userName= userObj.userName, userEmail= userObj.userEmail, userPhoneNumber= userObj.userPhoneNumber)
        self.userList.append(user)
        return user
    
    
    