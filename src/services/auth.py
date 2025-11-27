from fastapi import Depends, HTTPException, status
from typing import Annotated
from src.repository.users import UserRepository
from src.schemas.users import CreateUser , UserResponse
from src.schemas.auth import LoginRequest, TokenResponse
from src.utils.pass_hashing import Hasher
from src.utils.jwt import create_access_token

class AuthService:
    def __init__(self, repo: Annotated[UserRepository, Depends(UserRepository)]):
        self.repo = repo

    def register_user(self, data: CreateUser) -> UserResponse:
        existing = self.repo.get_user(data.email)
        if existing:
            raise HTTPException(status_code=409, detail="Email already registered")

        user_dict = data.model_dump()
        user_dict["password"] = Hasher.hash_password(user_dict["password"])
        new_user = self.repo.register_user(user_dict)

        return UserResponse(
            id=new_user.id,
            name=new_user.name,
            email=new_user.email,
            created_at=new_user.created_at
        )


    def login(self, data: LoginRequest) -> TokenResponse:
        user = self.repo.get_user(data.email)
        if not user:
            raise HTTPException(status_code=400, detail="Invalid credentials")
        if not Hasher.verify_password(data.password, user.password):
            raise HTTPException(status_code=400, detail="Invalid credentials")
        token = create_access_token({"user_id": str(user.id)})
        return TokenResponse(access_token=token)
