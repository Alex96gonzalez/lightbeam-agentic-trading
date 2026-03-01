# LIGHTBEAM - Autonomous Agentic Trading System

AI-powered crypto trading using CrewAI + Hummingbot.

## Setup

```bash
cd lightbeam
cp .env.example .env
# Edit .env with your OPENAI_API_KEY

# Create venv
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run
python src/main.py
```

## Architecture

- **CrewAI** - 5 agents (Researcher, Technical Analyst, Quant, Risk Manager, Fund Manager)
- **Hummingbot** - Trade execution via API
- **OpenClaw** - Orchestration (future)

## Rules

1. Paper first - always test on testnet
2. Ask before real trades
3. Log everything

## Files

```
lightbeam/
├── src/
│   ├── main.py
│   ├── agents/     # 5 agent definitions
│   ├── crew/      # Crew orchestration
│   └── tools/     # Hummingbot connection
├── .env.example
└── requirements.txt
```
