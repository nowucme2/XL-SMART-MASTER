from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.core.config import get_settings
from app.core.security import create_token, hash_password, verify_password
from app.domain.schemas import TokenPair, UserCreate
from app.models import User
from app.repositories.users import UserRepository

class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.users = UserRepository(db)

    def authenticate(self, email: str, password: str) -> TokenPair:
        user = self.users.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password) or not user.is_active:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        settings = get_settings()
        return TokenPair(
            access_token=create_token(str(user.id), "access", minutes=settings.access_token_expire_minutes),
            refresh_token=create_token(str(user.id), "refresh", days=settings.refresh_token_expire_days),
        )

    def create_user(self, payload: UserCreate) -> User:
        if self.users.get_by_email(payload.email):
            raise HTTPException(status_code=409, detail="Email already exists")
        user = User(email=payload.email, full_name=payload.full_name, role=payload.role,
                    organization_id=payload.organization_id, hashed_password=hash_password(payload.password))
        return self.users.add(user)
