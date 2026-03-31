# AI Resume Customizer Using Agentic AI

A powerful, modular, multi-agent AI system designed to optimize resumes for Applicant Tracking Systems (ATS) and tailor them to specific job descriptions.

## 🚀 Overview

This project implements a robust, scalable framework using a multi-agent architecture. By separating concerns into distinct agents, the system ensures high-quality, non-hallucinated, and strictly formatted resume improvements. The architecture is designed for future integration with the Google Agent Development Kit (ADK) and deployment in Google Cloud.

The system comprises three independent, CLI-testable agents:
1. **Coordinator Agent**: Orchestrates the workflow between the ATS Scorer and the Resume Customizer, managing data flow and ensuring strict JSON outputs.
2. **ATS Scoring Agent**: Analyzes the initial resume against target job descriptions to calculate an ATS score and identify missing keywords or areas for improvement.
3. **Resume Customizer Agent**: Refines and tailors the resume content realistically based on the feedback from the ATS Scorer, without inventing false experience.

## 📊 Architecture & Process Flow

The system employs a main-controller pattern where the Coordinator acts as the central hub:

![Process Flow of Multi-Agent Resume Optimization System](process_flow.png)

1. The User inputs their current **Resume** and the target **Job Description**.
2. The **Coordinator Agent** receives this input and routes it to the **ATS Scoring Agent**.
3. The **ATS Scoring Agent** evaluates the resume and returns a strict JSON containing the Score and Missing Keywords.
4. The **Coordinator Agent** then takes the original Resume AND the JSON Feedback and passes them to the **Resume Customizer Agent**.
5. The **Resume Customizer Agent** safely incorporates the keywords and improves the metrics.
6. The **Coordinator Agent** returns the Final ATS Score, Missing Keywords, and the Improved Resume back to the User.

## 📁 Project Structure

- `coordinator_agent/` - Manages the end-to-end resume optimization pipeline.
- `ats_scoring_agent/` - Evaluates the resume and provides actionable feedback.
- `resume_customizer_agent/` - Implements the suggested improvements safely.

## 🛠️ Technology Stack
- **Python**: Core programming language.
- **Agentic Framework**: Modular agent design ready for Google ADK.
- **LLM Integration**: Designed to be integrated with Google Vertex AI or similar large language models for intelligent text processing.

## ⚙️ Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Argonebee/AI-Resume-Customizer-Using-Agentic-AI.git
   cd AI-Resume-Customizer-Using-Agentic-AI
   ```

2. **Set up Virtual Environments and Install Dependencies:**
   Each agent has its own requirements. Navigate to each directory and install them:
   
   ```bash
   cd coordinator_agent
   pip install -r requirements.txt
   
   # Repeat for ats_scoring_agent and resume_customizer_agent
   ```

3. **Environment Variables:**
   Configure your `.env` files within the agent directories (e.g., `ats_scoring_agent/.env`) with necessary API keys (like Google Vertex AI credentials).

## 💡 Usage
*Instructions on running each agent via CLI will be detailed here based on specific implementation parameters.*
