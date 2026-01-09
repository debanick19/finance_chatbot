import re
from typing import Tuple, Optional


def _clean(text: str) -> str:
    return text.lower().strip()


def route_intent(question: str, known_funds: Optional[list] = None) -> Tuple[Optional[str], dict]:
    """Return (intent, params).

    Supported intents:
    - total_holdings
    - total_trades
    - buy_sell_counts
    - best_performing_fund
    - aggregate_pnl (expects period: MTD/QTD/YTD)
    """
    q = _clean(question)
    params = {}

    # Best performing fund by YTD
    if "best" in q and ("ytd" in q or "year" in q or "best performing" in q):
        return "best_performing_fund", params

    # Aggregate P&L
    m = re.search(r"\b(mtd|qtd|ytd)\b", q)
    if m and ("p&l" in q or "pnl" in q or "pl" in q or "profit" in q):
        params["period"] = m.group(1).upper()
        # try extract fund name
        for_kw = re.search(r"for ([a-z0-9 \-]+)", q)
        if for_kw:
            params["fund"] = for_kw.group(1).strip().title()
        return "aggregate_pnl", params

    # Total holdings
    if ("holdings" in q or "number of holdings" in q or "total holdings" in q) and ("for" in q or "of" in q):
        # extract fund after 'for' or 'of'
        for_kw = re.search(r"(?:for|of) ([a-z0-9 \-]+)", q)
        if for_kw:
            params["fund"] = for_kw.group(1).strip().title()
            return "total_holdings", params

    # Total trades / performance rows
    if ("trades" in q or "performance rows" in q or "number of trades" in q or "total trades" in q) and ("for" in q or "of" in q):
        for_kw = re.search(r"(?:for|of) ([a-z0-9 \-]+)", q)
        if for_kw:
            params["fund"] = for_kw.group(1).strip().title()
            return "total_trades", params

    # Buy vs Sell counts
    if ("buy" in q or "sell" in q) and ("for" in q or "of" in q or "counts" in q):
        for_kw = re.search(r"(?:for|of) ([a-z0-9 \-]+)", q)
        if for_kw:
            params["fund"] = for_kw.group(1).strip().title()
            return "buy_sell_counts", params

    return None, {}
