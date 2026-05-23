from app.database import Base
from sqlalchemy import Column, Integer, String, DateTime
import datetime


class JobLead(Base):
    __tablename__ = "job_leads"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, index=True)
    position = Column(String)
    apply_url = Column(String, nullable=True)
    source = Column(String, nullable=True)
    added_at = Column(DateTime, default=datetime.datetime.utcnow)
