from app.core.database import Base, SessionLocal, engine
from app.domain.enums import UserRole
from app.domain.schemas import UserCreate
from app.models import Organization, Project
from app.services.auth import AuthService

Base.metadata.create_all(bind=engine)
db = SessionLocal()
try:
    org = db.query(Organization).filter_by(name="Acme Payments").first() or Organization(name="Acme Payments", description="Seed client organization")
    db.add(org); db.commit(); db.refresh(org)
    service = AuthService(db)
    users = [
        UserCreate(email="admin@example.com", full_name="Platform Admin", password="ChangeMe123!", role=UserRole.ADMIN),
        UserCreate(email="consultant@example.com", full_name="Security Consultant", password="ChangeMe123!", role=UserRole.CONSULTANT, organization_id=org.id),
        UserCreate(email="client@example.com", full_name="Client User", password="ChangeMe123!", role=UserRole.CLIENT, organization_id=org.id),
    ]
    for user in users:
        if not service.users.get_by_email(user.email):
            service.create_user(user)
    consultant = service.users.get_by_email("consultant@example.com")
    client = service.users.get_by_email("client@example.com")
    if not db.query(Project).first():
        db.add(Project(name="PCI DSS Firewall Review", description="Phase 1 sample project", organization_id=org.id, consultant_id=consultant.id, client_id=client.id))
        db.commit()
finally:
    db.close()
