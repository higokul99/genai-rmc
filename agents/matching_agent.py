# agents/matching_agent.py
from utils.dummy_data import JOB_DESCRIPTIONS
from utils.llm import call_llm

class MatchingAgent:
    def match_profile_to_job(self, profile, job_id):
        jd = JOB_DESCRIPTIONS.get(job_id)
        if not jd:
            return "Job not found."
        matching_skills = set(profile['skills']).intersection(set(jd['required_skills']))
        if matching_skills == set(jd['required_skills']):
            status = "Suitable"
        elif matching_skills:
            status = "Suitable with training"
        else:
            status = "Not suitable"

        prompt = f"Summarize suitability of {profile['name']} for {jd['title']}. Matching skills: {matching_skills}. Status: {status}"
        summary = call_llm(prompt)
        return {"status": status, "summary": summary}
