"""Technical Analyst Agent - Analyzes charts"""
from crewai import Agent
from langchain_openai import ChatOpenAI
import os

llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4"), api_key=os.getenv("OPENAI_API_KEY"))

def create_technical_analyst_agent():
    return Agent(
        role="Technical Analyst",
        backstory="""You are a master technical analyst with deep expertise 
        in reading price charts, identifying patterns, and using indicators 
        like RSI, MACD, Bollinger Bands, Ichimoku Cloud.""",
        goal="Analyze charts and identify optimal entry/exit points",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
