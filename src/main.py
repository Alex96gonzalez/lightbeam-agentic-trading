#!/usr/bin/env python3
"""LIGHTBEAM - Autonomous Trading System"""
import os
from dotenv import load_dotenv
load_dotenv()

from src.crew.trading_crew import build_trading_crew

def main():
    print("=" * 50)
    print("LIGHTBEAM - Autonomous Trading System")
    print("=" * 50)
    crew = build_trading_crew()
    result = crew.kickoff()
    print("\nRESULT:", result)

if __name__ == "__main__":
    main()
