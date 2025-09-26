# agents/career_agent.py
from utils.dummy_data import COURSES
from utils.llm import call_llm

class CareerAgent:
    def provide_guidance(self, profile):
        prompt = f"Career guidance for {profile['name']} with skills {profile['skills']} and aspirations {profile['aspirations']}"
        guidance = call_llm(prompt)
        # Recommend a dummy course
        recommended_courses = [c['title'] for c in COURSES if set(c['skills']).intersection(set(profile['skills']))]
        return {"guidance": guidance, "recommended_courses": recommended_courses}
