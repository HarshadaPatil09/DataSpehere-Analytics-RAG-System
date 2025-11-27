from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends
from src.database.connection import get_db
from src.models.users import User


class UserRepository:
    def __init__(self, db: Annotated[Session, Depends(get_db)]):
        self.db = db

    def get_user(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    def get_user_by_id(self, user_id):
        return self.db.query(User).filter(User.id == user_id).first()

    def register_user(self, user_dict: dict):
        try:
            user = User(**user_dict)
            self.db.add(user)
            self.db.commit()
            self.db.refresh(user)
            return user
        except Exception as e:
            self.db.rollback()
            raise e
