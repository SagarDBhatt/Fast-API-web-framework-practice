from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query
from service.UserService import UserServ
from entity.User import User
from DTO.UserRequestDTO import UserRequest

UserController = APIRouter(prefix="/users/v1", tags=["users"])

def get_service():
    return UserServ()


@UserController.get("/getAllUsers")
def get_all_users(service: UserServ = Depends(get_service)) -> list[User]:
    return service.get_all_users()


@UserController.get("/")
def get_user_by_id(userId: UUID = Query(..., title="UserId UUID"), 
                   service: UserServ = Depends(get_service))-> Optional[User]:
    return service.get_user_by_id(userId)



@UserController.post("/add")
def add_user(user: UserRequest, service: UserServ = Depends(get_service)):
    return service.add_user(user)
    
    