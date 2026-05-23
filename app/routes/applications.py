from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, Form, HTTPException, Request, Response
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.dependencies import get_db
from app.crud import application as crud
from app.schemas.application import ApplicationCreate, ApplicationUpdate, ApplicationResponse
from app.services import notification
from app.models.application import Application
from fastapi.responses import RedirectResponse



router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


def cad(application) -> dict:
    return {
        "id": application.id,
        "position": application.position,
        "company_name": application.company_name,
        "status": application.status,
        "applied_date": application.applied_date.isoformat() if application.applied_date else None,
    }


@router.get("/", response_class=HTMLResponse)
async def handler(request: Request, db: Session = Depends(get_db)):
    result = crud.get_applications(db)
    return templates.TemplateResponse(
        request=request, name="index.html", context={"applications": result}
    )


@router.post("/applications/", response_model=ApplicationResponse)
async def create_application(
    request: Request, 
    db: Session = Depends(get_db),
    company_name: str = Form(...),
    position: str = Form(...),
    status: Optional[str] = Form("Applied"),
    applied_date: Optional[date] = Form(date.today())
    ):
    application_data = ApplicationCreate(
        company_name=company_name,
        position=position,
        status=status,
        applied_date=applied_date,
    )
    application = crud.create_application(db=db, application_data=application_data)
    notification.send_notification("application_created", cad(application))
    return templates.TemplateResponse(
        request=request, name="partials/application_row.html", context={"application": application}
    )


@router.post("/applications/{id}/update", response_class=HTMLResponse)
async def update_application(
    request: Request,
    id: int, 
    db: Session = Depends(get_db),
    company_name: str = Form(...),
    position: str = Form(...),
    status: Optional[str] = Form("Applied"),
    applied_date: Optional[date] = Form(date.today())
    ):
    application_data = ApplicationUpdate(
        company_name=company_name,
        position=position,
        status=status,
        applied_date=applied_date
    )
    updated_application = crud.update_application(db=db, id=id, application_data=application_data)
    if not updated_application:
        raise HTTPException(status_code=404, detail="Application not found")
    notification.send_notification("application_updated", cad(updated_application))
    return templates.TemplateResponse(
        request=request, name="partials/application_row.html", context={"application": updated_application}
    )


@router.delete("/applications/{id}/delete")
async def delete_application(id: int, db: Session = Depends(get_db)):
    result = crud.delete_application(db=db, id=id)
    if result is None:
        raise HTTPException(status_code=404, detail="Application not found")
    notification.send_notification("application_deleted", cad(result))
    return Response(status_code=200)


@router.get("/applications/{id}/edit", response_class=HTMLResponse)
async def edit_application(request: Request, id: int, db: Session = Depends(get_db)):
    application = crud.get_application(db=db, id=id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return templates.TemplateResponse(
        request=request, name="partials/edit_row.html", context={"application": application}
    )


@router.get("/applications/{id}/cancel", response_class=HTMLResponse)
async def cancel_edit(request: Request, id: int, db: Session = Depends(get_db)):
    application = crud.get_application(db=db, id=id)
    return templates.TemplateResponse(
        request=request, name="partials/application_row.html", context={"application": application}
    )


@router.get("/applications/{id}", response_model=ApplicationResponse)
async def get_application(id: int, db: Session = Depends(get_db)):
    application = crud.get_application(db=db, id=id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application


@router.get("/stats", response_class=HTMLResponse)
async def get_stats(request: Request, db: Session = Depends(get_db)):
    total = db.query(func.count(Application.id)).scalar()
    results = db.query(Application.status, func.count(Application.id)).group_by(Application.status).all()
    by_status = {status: count for status, count in results}
    return templates.TemplateResponse(
        request=request, name="partials/stats_card.html", 
        context={"total": total, "by_status": by_status}
    )


@router.get("/applications-list")
async def list_applications(db: Session = Depends(get_db)):
    return crud.get_applications(db=db)