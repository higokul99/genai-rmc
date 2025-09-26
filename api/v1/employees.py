# api/v1/employees.py
from fastapi import APIRouter
from agents.profile_agent import ProfileAgent
from agents.career_agent import CareerAgent

router = APIRouter()
profile_agent = ProfileAgent()
career_agent = CareerAgent()

@router.get("/options")
def employee_options(emp_id: int, action: str):
    profile = profile_agent.get_profile(emp_id)
    if action == "career_guidance":
        return career_agent.provide_guidance(profile)
    return {"profile": profile}
