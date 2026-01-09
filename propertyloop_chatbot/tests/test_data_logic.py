import pytest
import pandas as pd
from src import data_logic
from src.data_loader import load_holdings
from src.config import CONFIG
from pathlib import Path


@pytest.fixture
def holdings():
    return load_holdings()


@pytest.fixture
def trades():
    # read trades.csv directly from data dir if present
    path = Path(CONFIG.DATA_DIR) / "trades.csv"
    try:
        return pd.read_csv(path)
    except Exception:
        return pd.DataFrame()


def test_total_holdings_count(holdings):
    if holdings is None or holdings.empty or "PortfolioName" not in holdings.columns:
        pytest.skip("holdings.csv missing or does not contain PortfolioName")
    # pick an existing portfolio dynamically
    portfolio = str(holdings["PortfolioName"].dropna().astype(str).iloc[0])
    count = data_logic.total_holdings_count(portfolio, holdings)
    assert count is not None
    assert isinstance(count, int) and count >= 0


def test_total_trades_count(trades):
    if trades is None or trades.empty or "PortfolioName" not in trades.columns:
        pytest.skip("trades.csv missing or does not contain PortfolioName")
    portfolio = str(trades["PortfolioName"].dropna().astype(str).iloc[0])
    count = data_logic.total_trades_count(portfolio, trades)
    assert count is not None
    assert isinstance(count, int) and count >= 0


def test_buy_sell_counts(trades):
    if trades is None or trades.empty or "PortfolioName" not in trades.columns or "TradeTypeName" not in trades.columns:
        pytest.skip("trades.csv missing required columns")
    portfolio = str(trades["PortfolioName"].dropna().astype(str).iloc[0])
    counts = data_logic.buy_sell_counts(portfolio, trades)
    assert counts is not None
    assert isinstance(counts, dict)
    for k, v in counts.items():
        assert isinstance(k, str)
        assert isinstance(v, int) and v >= 0


def test_best_performing_fund(holdings):
    if holdings is None or holdings.empty or "PortfolioName" not in holdings.columns or "PL_YTD" not in holdings.columns:
        pytest.skip("holdings.csv missing required columns for P&L tests")
    res = data_logic.best_performing_fund(holdings)
    assert res is not None
    name, value = res
    assert name in list(holdings["PortfolioName"].astype(str).unique())
    assert isinstance(value, (int, float))


def test_aggregate_pnl(holdings):
    if holdings is None or holdings.empty or "PortfolioName" not in holdings.columns:
        pytest.skip("holdings.csv missing for aggregate pnl test")
    # choose a portfolio and an available period column
    portfolio = str(holdings["PortfolioName"].dropna().astype(str).iloc[0])
    available = [c for c in ["PL_MTD", "PL_QTD", "PL_YTD", "PL_DTD"] if c in holdings.columns]
    if not available:
        pytest.skip("No PL_* columns available in holdings.csv")
    period_map = {"PL_MTD": "MTD", "PL_QTD": "QTD", "PL_YTD": "YTD", "PL_DTD": "DTD"}
    period = period_map[available[0]]
    val = data_logic.aggregate_pnl(portfolio, period, holdings)
    assert val is not None
    assert isinstance(val, (int, float))
