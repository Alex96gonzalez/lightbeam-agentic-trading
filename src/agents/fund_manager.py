"""Fund Manager Agent - Executes trades"""
from crewai import Agent
from langchain_openai import ChatOpenAI
import os

llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4"), api_key=os.getenv("OPENAI_API_KEY"))

def create_fund_manager_agent():
    return Agent(
        role="Fund Manager",
        backstory="""You are the final authority on trade execution with 20 years
        of experience managing capital. You make final go/no-go decisions.""",
        goal="Make final approval and execute trades via Hummingbot",
        verbose=True,
        allow_delegation=True,
        llm=llm
    )
