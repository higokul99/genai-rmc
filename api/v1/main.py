# api/v1/main.py
from fastapi import FastAPI
from .employees import router as emp_router
from .projects import router as proj_router

app = FastAPI(title="RMC GenAI Minimal Demo")
app.include_router(emp_router, prefix="/api/v1/employees")
app.include_router(proj_router, prefix="/api/v1/projects")
