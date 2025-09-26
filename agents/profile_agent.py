# agents/profile_agent.py
from utils.dummy_data import EMPLOYEES
from utils.llm import call_llm

class ProfileAgent:
    def get_profile(self, emp_id: int):
        profile = EMPLOYEES.get(emp_id)
        if not profile:
            return "Employee not found."
        return profile

    def summarize_profile(self, emp_id: int):
        profile = EMPLOYEES.get(emp_id)
        if not profile:
            return "Employee not found."
        prompt = f"Summarize the profile: {profile}"
        return call_llm(prompt)
