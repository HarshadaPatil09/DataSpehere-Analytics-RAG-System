from fastapi import APIRouter, Depends, HTTPException
from src.schemas.users import CreateUser , UserResponse
from src.schemas.auth import LoginRequest, TokenResponse
from src.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", response_model=UserResponse)
def register_user(data: CreateUser, service: AuthService = Depends(AuthService)):
    try:
        return service.register_user(data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Registration failed: {str(e)}")


@router.post("/login", response_model=TokenResponse)
def login_user(data: LoginRequest, service: AuthService = Depends(AuthService)):
    try:
        return service.login(data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Login failed: {str(e)}")
