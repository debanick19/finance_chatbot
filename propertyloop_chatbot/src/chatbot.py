from .data_loader import load_holdings
from .intent_router import route_intent
from .data_logic import (
    total_holdings_count,
    total_trades_count,
    buy_sell_counts,
    best_performing_fund,
    aggregate_pnl,
)
from .guardrails import enforce_fallback
from .config import CONFIG
import pandas as pd


class Chatbot:
    def __init__(self):
        # holdings.csv contains PL_* columns and PortfolioName
        self.holdings = load_holdings()
        # trades.csv is used only for trade counts and TradeTypeName
        try:
            trades_path = CONFIG.DATA_DIR / "trades.csv"
            self.trades = pd.read_csv(trades_path)
        except Exception:
            self.trades = pd.DataFrame()

    def answer(self, question: str) -> str:
        intent, params = route_intent(question)
        if not intent:
            return enforce_fallback()

        # Use holdings for P&L and portfolio-level aggregation
        if intent == "total_holdings":
            portfolio = params.get("fund")
            if not portfolio:
                return enforce_fallback()
            count = total_holdings_count(portfolio, self.holdings)
            if count is None:
                return enforce_fallback()
            return f"Total holdings for {portfolio}: {count}"

        if intent == "total_trades":
            portfolio = params.get("fund")
            if not portfolio:
                return enforce_fallback()
            count = total_trades_count(portfolio, self.trades)
            if count is None:
                return enforce_fallback()
            return f"Total trades for {portfolio}: {count}"

        if intent == "buy_sell_counts":
            portfolio = params.get("fund")
            if not portfolio:
                return enforce_fallback()
            counts = buy_sell_counts(portfolio, self.trades)
            if counts is None:
                return enforce_fallback()
            buy = counts.get("buy", counts.get("buy ", 0))
            sell = counts.get("sell", counts.get("sell ", 0))
            return f"Buy: {buy}, Sell: {sell}"

        if intent == "best_performing_fund":
            res = best_performing_fund(self.holdings)
            if not res:
                return enforce_fallback()
            name, value = res
            return f"Best performing fund by YTD: {name} with PL_YTD {value}"

        if intent == "aggregate_pnl":
            portfolio = params.get("fund")
            period = params.get("period")
            if not portfolio or not period:
                return enforce_fallback()
            pnl = aggregate_pnl(portfolio, period, self.holdings)
            if pnl is None:
                return enforce_fallback()
            return f"{period} P&L for {portfolio}: {pnl}"

        return enforce_fallback()
