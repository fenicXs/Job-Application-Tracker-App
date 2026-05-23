from pydantic import BaseModel
from typing import Optional
import datetime as dt

class ApplicationBase(BaseModel):
    company_name: str
    position: str
    status: Optional[str] = "Applied"
    applied_date: Optional[dt.date] = None
    # apply_url: Optional[str] = None
    # source: Optional[str] = None

class ApplicationCreate(ApplicationBase):
    pass

class ApplicationUpdate(ApplicationBase):
    company_name: Optional[str] = None
    position: Optional[str] = None
    status: Optional[str] = None
    applied_date: Optional[dt.date] = None

class ApplicationResponse(ApplicationBase):
    id: int

    class Config:
        from_attributes = True
