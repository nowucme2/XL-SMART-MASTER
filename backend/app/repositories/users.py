from sqlalchemy import select
from app.models import User
from app.repositories.base import Repository

class UserRepository(Repository):
    def get_by_email(self, email: str) -> User | None:
        return self.db.scalar(select(User).where(User.email == email))
    def get(self, user_id: int) -> User | None:
        return self.db.get(User, user_id)
