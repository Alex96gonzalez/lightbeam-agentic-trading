"""Researcher Agent - Finds trading strategies"""
from crewai import Agent
from langchain_openai import ChatOpenAI
import os

llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4"), api_key=os.getenv("OPENAI_API_KEY"))

def create_researcher_agent():
    return Agent(
        role="Senior Researcher",
        backstory="""You are an expert quantitative researcher with 15 years 
        of experience finding alpha in financial markets. You've worked at 
        top hedge funds and know how to identify profitable trading strategies 
        from X, Reddit, academic papers, and proprietary sources.""",
        goal="Find 5-10 new trading strategies per research session",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
