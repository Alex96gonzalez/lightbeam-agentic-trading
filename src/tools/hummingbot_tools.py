"""Hummingbot Tools - Connect CrewAI to Hummingbot API"""
import requests
from crewai.tools import BaseTool
from typing import Optional

class HummingbotClient:
    def __init__(self):
        self.base_url = "http://localhost:8000"
        self.auth = ("admin", "admin")
    
    def get_positions(self, connector="hyperliquid_perpetual", account="master_account"):
        r = requests.post(f"{self.base_url}/trading/positions", json={"account_name": account, "connector_name": connector}, auth=self.auth)
        return r.json() if r.ok else {"error": r.text}
    
    def get_orders(self, connector="hyperliquid_perpetual", account="master_account"):
        r = requests.post(f"{self.base_url}/trading/orders/active", json={"account_name": account, "connector_name": connector}, auth=self.auth)
        return r.json() if r.ok else {"error": r.text}
    
    def place_order(self, trading_pair, trade_type, amount, order_type="MARKET", connector="hyperliquid_perpetual", account="master_account"):
        r = requests.post(f"{self.base_url}/trading/orders", json={"account_name": account, "connector_name": connector, "trading_pair": trading_pair, "trade_type": trade_type, "amount": amount, "order_type": order_type, "position_action": "OPEN"}, auth=self.auth)
        return r.json() if r.ok else {"error": r.text}

class GetPositionsTool(BaseTool):
    name: str = "get_positions"
    description: str = "Get open positions from Hummingbot"
    
    def _run(self, connector: str = "hyperliquid_perpetual", account: str = "master_account") -> dict:
        return HummingbotClient().get_positions(connector, account)

class GetOrdersTool(BaseTool):
    name: str = "get_orders"
    description: str = "Get active orders from Hummingbot"
    
    def _run(self, connector: str = "hyperliquid_perpetual", account: str = "master_account") -> dict:
        return HummingbotClient().get_orders(connector, account)

class PlaceOrderTool(BaseTool):
    name: str = "place_order"
    description: str = "Place a trading order on Hummingbot (PAPER TRADING ONLY)"
    
    def _run(self, trading_pair: str, trade_type: str, amount: float, order_type: str = "MARKET", connector: str = "hyperliquid_perpetual", account: str = "master_account") -> dict:
        return HummingbotClient().place_order(trading_pair, trade_type, amount, order_type, connector, account)
