from enum import StrEnum

class UserRole(StrEnum):
    ADMIN = "admin"
    CONSULTANT = "consultant"
    CLIENT = "client"

class ProjectStatus(StrEnum):
    DRAFT = "draft"
    ACTIVE = "active"
    ASSESSMENT_READY = "assessment_ready"
    REMEDIATION = "remediation"
    REPORTING = "reporting"
    CLOSED = "closed"
