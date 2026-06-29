from datetime import datetime
from pydantic import BaseModel, EmailStr, Field
from app.domain.enums import ProjectStatus, UserRole

class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class OrganizationCreate(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    description: str | None = None

class OrganizationRead(OrganizationCreate):
    id: int
    created_at: datetime
    model_config = {"from_attributes": True}

class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str = Field(min_length=10)
    role: UserRole
    organization_id: int | None = None

class UserRead(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: UserRole
    is_active: bool
    organization_id: int | None
    model_config = {"from_attributes": True}

class ProjectCreate(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    description: str | None = None
    organization_id: int
    consultant_id: int | None = None
    client_id: int | None = None

class ProjectRead(BaseModel):
    id: int
    name: str
    description: str | None
    status: ProjectStatus
    organization_id: int
    consultant_id: int | None
    client_id: int | None
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}

class DashboardSummary(BaseModel):
    projects_total: int
    active_projects: int
    closed_projects: int
    organizations_total: int
    users_total: int
    evidence_pending: int = 0
    compliance_percent: float = 0.0
