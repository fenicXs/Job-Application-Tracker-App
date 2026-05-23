from typing import List
from app.schemas import application
from app.services import notification
from app.database import SessionLocal
from app.models.application import Application
from sqlalchemy.orm import Session

def get_applications(db: "Session") -> List[Application]:
    return db.query(Application).all()

def get_application(db: "Session", id: int) -> Application:
    return db.query(Application).filter(Application.id == id).first()

def create_application(db: "Session", application_data: application.ApplicationCreate) -> Application:
    db_application = Application(**application_data.model_dump())
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application

def update_application(db: "Session", id: int, application_data: application.ApplicationUpdate) -> Application:
    db_application = db.query(Application).filter(Application.id == id).first()
    if not db_application:
        return None
    
    for key, value in application_data.model_dump(exclude_unset=True).items():
        setattr(db_application, key, value)
    
    db.commit()
    db.refresh(db_application)
    return db_application

def delete_application(db: "Session", id: int) -> Application:
    db_application = db.query(Application).filter(Application.id == id).first()
    if not db_application:
        return None
    db.delete(db_application)
    db.commit()
    return db_application