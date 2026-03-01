"""Quantitative Analyst Agent - Backtests strategies"""
from crewai import Agent
from langchain_openai import ChatOpenAI
import os

llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4"), api_key=os.getenv("OPENAI_API_KEY"))

def create_quantitative_analyst_agent():
    return Agent(
        role="Quantitative Analyst",
        backstory="""You are a PhD-level quant with expertise in statistical 
        analysis, backtesting, and strategy optimization. You know how to 
        calculate Sharpe ratio, maximum drawdown, win rate.""",
        goal="Backtest strategies and validate with statistical analysis",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
