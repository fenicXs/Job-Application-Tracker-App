from app.database import Base
from sqlalchemy import Column, Integer, String, DateTime


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, index=True)
    position = Column(String, index=True)
    status = Column(String, index=True)
    applied_date = Column(DateTime)
    # apply_url = Column(String, nullable=True)
    # source = Column(String, nullable=True)