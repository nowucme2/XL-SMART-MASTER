from sqlalchemy import select
from app.domain.enums import UserRole
from app.models import Project, User
from app.repositories.base import Repository

class ProjectRepository(Repository):
    def list_for_user(self, user: User) -> list[Project]:
        stmt = select(Project)
        if user.role == UserRole.CLIENT:
            stmt = stmt.where(Project.client_id == user.id)
        elif user.role == UserRole.CONSULTANT:
            stmt = stmt.where(Project.consultant_id == user.id)
        return list(self.db.scalars(stmt.order_by(Project.created_at.desc())).all())
