from sqlalchemy import select
from sqlalchemy.orm import Session

class Repository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, entity):
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return entity

    def list_all(self, model):
        return list(self.db.scalars(select(model)).all())
