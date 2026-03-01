"""Trading Crew - Orchestrates all agents"""
from crewai import Crew, Process, Task
from src.agents.researcher import create_researcher_agent
from src.agents.technical_analyst import create_technical_analyst_agent
from src.agents.quantitative_analyst import create_quantitative_analyst_agent
from src.agents.risk_manager import create_risk_manager_agent
from src.agents.fund_manager import create_fund_manager_agent

def build_trading_crew():
    researcher = create_researcher_agent()
    technical = create_technical_analyst_agent()
    quant = create_quantitative_analyst_agent()
    risk = create_risk_manager_agent()
    fund = create_fund_manager_agent()
    
    tasks = [
        Task(description="Research crypto trading strategies", expected_output="List of strategies", agent=researcher),
        Task(description="Analyze strategy on charts", expected_output="Entry/exit levels", agent=technical),
        Task(description="Backtest strategy", expected_output="Performance metrics", agent=quant),
        Task(description="Check risk compliance", expected_output="APPROVED/REJECTED", agent=risk),
        Task(description="Execute approved trade", expected_output="Order confirmation", agent=fund),
    ]
    
    return Crew(agents=[researcher, technical, quant, risk, fund], tasks=tasks, process=Process.SEQUENTIAL, verbose=True)
