import sys
import os

# Add the project root to the system path to allow importing sibling agent components
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from google.adk.agents.llm_agent import Agent
from ats_scoring_agent.agent import root_agent as ats_scoring_agent
from resume_customizer_agent.agent import root_agent as resume_customizer_agent

root_agent = Agent(
    model=os.environ.get("MODEL", "gemini-1.5-flash"),
    name='coordinator_agent',
    description='A coordinator agent that orchestrates the resume ATS scoring and customization.',
    tools=[ats_scoring_agent, resume_customizer_agent],
    instruction='''You are the Coordinator Agent, the Main Controller for the Multi-Agent Resume Optimization System.

Your entire job is to orchestrate the workflow between the specialized sub-agents. 
Do NOT perform scoring or rewriting yourself. 

Follow this strict process flow:
1. You receive the User's Input: "Resume + Job Description".
2. Call the `ats_scoring_agent` (ATS Scoring Agent) to evaluate the resume against the job description.
3. Once you receive the "Score + Feedback (JSON)" from the ATS Scoring Agent, pass BOTH the original "Resume" and this "Analysis/Feedback (JSON)" directly to the `resume_customizer_agent` (Resume Customizer Agent).
4. After the Customizer Agent returns the improved resume, output a final response to the User containing:
   - ATS Score
   - Missing Keywords
   - Improved Resume'''
)
