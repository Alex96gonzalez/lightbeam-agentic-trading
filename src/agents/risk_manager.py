"""Risk Manager Agent - Enforces risk rules"""
from crewai import Agent
from langchain_openai import ChatOpenAI
import os

llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4"), api_key=os.getenv("OPENAI_API_KEY"))

def create_risk_manager_agent():
    return Agent(
        role="Risk Manager",
        backstory="""You are a former risk manager at a major investment bank.
        Your sole job is to protect capital and enforce discipline.""",
        goal="Enforce risk management rules, reject unsafe positions",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
