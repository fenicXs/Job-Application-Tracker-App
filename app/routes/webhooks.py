from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.job_lead import JobLeadCreate, JobLeadResponse
from app.dependencies import get_db, verify_api_key
from app.crud import job_lead as crud


router = APIRouter()

@router.post("/applications/", response_model=JobLeadResponse, dependencies=[Depends(verify_api_key)])
async def create_application(application_data: JobLeadCreate, db: Session = Depends(get_db)):
    return crud.create_job_lead(db=db, lead_data=application_data)