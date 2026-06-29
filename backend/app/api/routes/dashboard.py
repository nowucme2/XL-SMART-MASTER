from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.api.deps import get_current_user
from app.core.database import get_db
from app.domain.enums import ProjectStatus
from app.domain.schemas import DashboardSummary
from app.models import Organization, Project, User

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary", response_model=DashboardSummary)
def summary(db: Session = Depends(get_db), _: User = Depends(get_current_user)) -> DashboardSummary:
    total = db.scalar(select(func.count(Project.id))) or 0
    closed = db.scalar(select(func.count(Project.id)).where(Project.status == ProjectStatus.CLOSED)) or 0
    orgs = db.scalar(select(func.count(Organization.id))) or 0
    users = db.scalar(select(func.count(User.id))) or 0
    return DashboardSummary(projects_total=total, active_projects=total - closed, closed_projects=closed, organizations_total=orgs, users_total=users)
