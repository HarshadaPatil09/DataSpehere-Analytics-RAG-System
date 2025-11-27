from fastapi import APIRouter, Depends, HTTPException
from uuid import uuid4
from src.schemas.session import CreateSession, SessionResponse
from src.services.session import SessionService
from src.utils.dependecies import get_current_user_id

router = APIRouter(prefix="/session", tags=["Session"])

@router.post("/", response_model=SessionResponse)
def create_session(
    data: CreateSession,
    user_id: str = Depends(get_current_user_id),
    service: SessionService = Depends(SessionService)
):
    try:
        payload = data.model_dump()
        payload["id"] = uuid4()
        payload["user_id"] = user_id

        return service.create_session(payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Create session failed: {str(e)}")
