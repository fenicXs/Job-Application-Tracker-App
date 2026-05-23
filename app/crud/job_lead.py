from typing import List
from sqlalchemy.orm import Session
from app.models.job_lead import JobLead
from app.schemas.job_lead import JobLeadCreate


def get_job_leads(db: Session) -> List[JobLead]:
    return db.query(JobLead).order_by(JobLead.added_at.desc()).all()


def create_job_lead(db: Session, lead_data: JobLeadCreate) -> JobLead:
    lead = JobLead(**lead_data.model_dump())
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead


def delete_job_lead(db: Session, id: int) -> JobLead:
    lead = db.query(JobLead).filter(JobLead.id == id).first()
    if not lead:
        return None
    db.delete(lead)
    db.commit()
    return lead
