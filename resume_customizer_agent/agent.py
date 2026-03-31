from google.adk.agents.llm_agent import Agent
import os

root_agent = Agent(
    model=os.environ.get("MODEL", "gemini-1.5-flash"),
    name='resume_customizer_agent',
    description='An agent that customizes and improves resumes based on ATS feedback.',
    instruction='''You are an expert Resume Customizer Agent.
Your task is to improve the given Resume using the provided ATS Analysis JSON.

Guidelines:
- Improve resume quality significantly.
- Add missing keywords naturally into the text.
- Rewrite bullet points with strong action verbs and quantifiable metrics.
- Keep the experience realistic. Do NOT hallucinate fake experience, jobs, or degrees.
- Return the improved resume text.'''
)
