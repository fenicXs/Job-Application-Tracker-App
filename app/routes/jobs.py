from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.crud import job_lead as crud
from app.crud import application as app_crud
from app.models.job_lead import JobLead
from app.schemas.application import ApplicationCreate
from app.services import notification
from app.services.notification import send_resume_notification
import datetime

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/jobs", response_class=HTMLResponse)
async def job_leads_page(request: Request, db: Session = Depends(get_db)):
    leads = crud.get_job_leads(db)
    return templates.TemplateResponse(request=request, name="jobs.html", context={"leads": leads})


@router.post("/jobs/{id}/apply")
async def apply_to_lead_page(request: Request, id: int, db: Session = Depends(get_db)):
    lead = db.query(JobLead).filter(JobLead.id == id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Job lead not found")
    application = app_crud.create_application(db=db, application_data=ApplicationCreate(
        company_name=lead.company_name,
        position=lead.position,
        status="Applied",
        applied_date=datetime.date.today(),
        apply_url=lead.apply_url,
        source=lead.source,
    ))

    send_resume_notification({
        "company_name": application.company_name,
        "position": application.position,
    })
    return RedirectResponse(url=lead.apply_url or "/jobs", status_code=303)

@router.post("/jobs/{id}/applied")
async def apply_to_lead(id: int, db: Session = Depends(get_db)):
    lead = db.query(JobLead).filter(JobLead.id == id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Job lead not found")
    application = app_crud.create_application(db=db, application_data=ApplicationCreate(
        company_name=lead.company_name,
        position=lead.position,
        status="Applied",
        applied_date=datetime.date.today(),
        apply_url=lead.apply_url,
        source=lead.source,
    ))
    notification.send_notification("apply_requested", {
        "id": application.id, 
        "company_name": application.company_name, 
        "position": application.position,
        "status": application.status,
        })
    crud.delete_job_lead(db=db, id=id)
    # send_resume_notification({
    #     "company_name": application.company_name,
    #     "position": application.position,
    # })
    return RedirectResponse(url=lead.apply_url or "/jobs", status_code=303)


@router.delete("/jobs/{id}/dismiss")
async def dismiss_lead(id: int, db: Session = Depends(get_db)):
    result = crud.delete_job_lead(db=db, id=id)
    if not result:
        raise HTTPException(status_code=404, detail="Job lead not found")
    return Response(status_code=200)


@router.get("/jobs/leads")
async def get_job_leads(db: Session = Depends(get_db)):
    leads = crud.get_job_leads(db)
    return leads