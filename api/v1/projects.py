# api/v1/projects.py
from fastapi import APIRouter
from agents.profile_agent import ProfileAgent
from agents.matching_agent import MatchingAgent

router = APIRouter()
profile_agent = ProfileAgent()
matching_agent = MatchingAgent()

@router.get("/match")
def match_employee(emp_id: int, job_id: int):
    profile = profile_agent.get_profile(emp_id)
    return matching_agent.match_profile_to_job(profile, job_id)
