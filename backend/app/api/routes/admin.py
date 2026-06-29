from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import require_roles
from app.core.database import get_db
from app.domain.enums import UserRole
from app.domain.schemas import OrganizationCreate, OrganizationRead, UserCreate, UserRead
from app.models import Organization, User
from app.repositories.base import Repository
from app.services.auth import AuthService

router = APIRouter(prefix="/admin", tags=["Administration"])

@router.post("/organizations", response_model=OrganizationRead, dependencies=[Depends(require_roles(UserRole.ADMIN))])
def create_organization(payload: OrganizationCreate, db: Session = Depends(get_db)) -> Organization:
    return Repository(db).add(Organization(**payload.model_dump()))

@router.get("/organizations", response_model=list[OrganizationRead], dependencies=[Depends(require_roles(UserRole.ADMIN, UserRole.CONSULTANT))])
def list_organizations(db: Session = Depends(get_db)) -> list[Organization]:
    return Repository(db).list_all(Organization)

@router.post("/users", response_model=UserRead, dependencies=[Depends(require_roles(UserRole.ADMIN))])
def create_user(payload: UserCreate, db: Session = Depends(get_db)) -> User:
    return AuthService(db).create_user(payload)
