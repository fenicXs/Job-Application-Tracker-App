from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
import os

router = APIRouter()

RESUME_PATH = "resume/AImain.tex"

@router.get("/resume/tex", response_class=PlainTextResponse)
async def get_resume_tex():
    with open(RESUME_PATH, "r") as f:
        return f.read()
