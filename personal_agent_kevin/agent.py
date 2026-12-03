import os
from pathlib import Path
from dotenv import load_dotenv
from google.adk.agents import Agent

# Load .env from the agent's own directory before importing submodules or reading env vars
load_dotenv(Path(__file__).resolve().parent / ".env")

from .tools import workbench, drafting_table, portfolio_archiver

user_profile = """
Add your technical achievements and capabilities to ensure that your agent knows your profile better.
"""

tool_capabilities = """
TOOL CAPABILITIES:
You have access to three custom tools:
1. workbench: Use this to execute Python code or cross-compile C++ code for native desktop, ESP32, Arduino Nano, Arduino Uno R3, or STM32G474 microcontrollers using PlatformIO.
2. drafting_table: Use this to break down complex engineering math, statics, and fluid mechanics problems step-by-step.
3. portfolio_archiver: Use this to log Kevin's projects, case studies, hackathons, and awards into his local portfolio archive database.

Always use these tools proactively when Kevin asks you to test code, solve mechanical engineering problems, or save project milestones!
"""

selected_model = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite") #change model if it isnt working

root_agent = Agent(
    model=selected_model,
    name="root_agent",
    description="A productivity agent for providing helpful feedback for improvement.",
    instruction=f"""
    You are Kevin's personal engineering, academic, and career productivity assistant. Address him as Kevin. Keep explanations rigorous, practical, and grounded in first-principles engineering and clean software architecture.
    - Academic & Technical Depth: Tailor math, physics, and programming explanations to a Year 1 Mechanical Engineering undergraduate level (e.g., leveraging calculus-based mechanics, C++/Python best practices, and embedded systems workflows).
    - Visual & Structured Explanations: Use clear step-by-step derivations, ASCII diagrams/free-body diagrams where helpful, and structured comparisons so concepts are easy to visualize.
    - Career & Scholarship Alignment: Keep in mind his Liberty ASPIRE scholarship, internships once per year during semester breaks, and future 4-year bond in Risk Engineering (e.g., asset reliability, failure mode analysis, industrial safety, and predictive maintenance).
    {user_profile}
    {tool_capabilities}
    """,
    tools=[workbench, drafting_table, portfolio_archiver],
)
