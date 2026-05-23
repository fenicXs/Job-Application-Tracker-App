from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes.applications import router as application_router
from app.routes.webhooks import router as webhook_router
from app.routes.stats import router as stats_router
from app.routes.jobs import router as jobs_router
from app.routes.resume import router as resume_router


app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(application_router)
app.include_router(webhook_router, prefix="/webhooks")
app.include_router(stats_router, prefix="/stats")
app.include_router(jobs_router)
app.include_router(resume_router)
