from sqlalchemy import func
from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.models.application import Application

router = APIRouter()

@router.get("/summary")
async def get_summary(db: Session = Depends(get_db)):
    total = db.query(func.count(Application.id)).scalar()
    results = db.query(Application.status, func.count(Application.id)).group_by(Application.status).all()
    
    return {
        "total": total,
        "by_status": {status: count for status, count in results}
    }