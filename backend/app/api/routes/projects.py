from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_current_user, require_roles
from app.core.database import get_db
from app.domain.enums import UserRole
from app.domain.schemas import ProjectCreate, ProjectRead
from app.models import Project, User
from app.repositories.base import Repository
from app.repositories.projects import ProjectRepository

router = APIRouter(prefix="/projects", tags=["Projects"])

@router.post("", response_model=ProjectRead)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db), user: User = Depends(require_roles(UserRole.ADMIN, UserRole.CONSULTANT))) -> Project:
    data = payload.model_dump()
    data["consultant_id"] = payload.consultant_id or user.id
    project = Project(**data)
    return Repository(db).add(project)

@router.get("", response_model=list[ProjectRead])
def list_projects(db: Session = Depends(get_db), user: User = Depends(get_current_user)) -> list[Project]:
    return ProjectRepository(db).list_for_user(user)
