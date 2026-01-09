import pandas as pd


def _ensure_columns(df: pd.DataFrame, required: list) -> bool:
    return df is not None and not df.empty and all(col in df.columns for col in required)


def _match_portfolio(df: pd.DataFrame, portfolio: str, portfolio_col: str = "PortfolioName"):
    if df is None or df.empty or portfolio_col not in df.columns:
        return pd.DataFrame()
    return df[df[portfolio_col].astype(str).str.strip().str.lower() == portfolio.strip().lower()]


def total_holdings_count(portfolio: str, holdings_df: pd.DataFrame):
    # Count holdings rows for a given PortfolioName
    if holdings_df is None or holdings_df.empty:
        return None
    df = _match_portfolio(holdings_df, portfolio, "PortfolioName")
    if df.empty:
        return None
    return int(len(df))


def total_trades_count(portfolio: str, trades_df: pd.DataFrame):
    # trades_df expected to contain PortfolioName; do not assume P&L here
    if trades_df is None or trades_df.empty:
        return None
    if "PortfolioName" not in trades_df.columns:
        return None
    df = _match_portfolio(trades_df, portfolio, "PortfolioName")
    if df.empty:
        return None
    return int(len(df))


def buy_sell_counts(portfolio: str, trades_df: pd.DataFrame):
    # Use TradeTypeName counts grouped for the portfolio
    if trades_df is None or trades_df.empty:
        return None
    if not _ensure_columns(trades_df, ["PortfolioName", "TradeTypeName"]):
        return None
    df = _match_portfolio(trades_df, portfolio, "PortfolioName")
    if df.empty:
        return None
    counts = df["TradeTypeName"].astype(str).str.strip().str.lower().value_counts().to_dict()
    return {k: int(v) for k, v in counts.items()}


def best_performing_fund(holdings_df: pd.DataFrame):
    # Use holdings_df PL_YTD grouped by PortfolioName
    if holdings_df is None or holdings_df.empty:
        return None
    if "PortfolioName" not in holdings_df.columns or "PL_YTD" not in holdings_df.columns:
        return None
    # Convert PL_YTD to numeric safely
    ser = pd.to_numeric(holdings_df["PL_YTD"], errors="coerce").fillna(0)
    grouped = holdings_df.assign(_pl=ser).groupby("PortfolioName", dropna=False)["_pl"].sum()
    if grouped.empty:
        return None
    best = grouped.idxmax()
    best_value = float(grouped.max())
    return best, best_value


def aggregate_pnl(portfolio: str, period: str, holdings_df: pd.DataFrame):
    # period: MTD/QTD/YTD/DTD -> map to PL_MTD, PL_QTD, PL_YTD, PL_DTD
    period_map = {"MTD": "PL_MTD", "QTD": "PL_QTD", "YTD": "PL_YTD", "DTD": "PL_DTD"}
    if holdings_df is None or holdings_df.empty:
        return None
    if period not in period_map:
        return None
    col = period_map[period]
    if "PortfolioName" not in holdings_df.columns or col not in holdings_df.columns:
        return None
    df = _match_portfolio(holdings_df, portfolio, "PortfolioName")
    if df.empty:
        return None
    try:
        val = float(pd.to_numeric(df[col], errors="coerce").fillna(0).sum())
    except Exception:
        return None
    return val
