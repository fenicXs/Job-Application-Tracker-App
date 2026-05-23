from pydantic import BaseModel
from typing import Optional
import datetime as dt


class JobLeadCreate(BaseModel):
    company_name: str
    position: str
    apply_url: Optional[str] = None
    source: Optional[str] = None


class JobLeadResponse(JobLeadCreate):
    id: int
    added_at: Optional[dt.datetime] = None

    class Config:
        from_attributes = True
