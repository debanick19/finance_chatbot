from src.chatbot import Chatbot
from src.config import CONFIG
from src.data_loader import load_holdings
from pathlib import Path
import pandas as pd
import pytest


def test_unknown_intent_returns_fallback():
    bot = Chatbot()
    resp = bot.answer("What is the meaning of life?")
    assert resp == CONFIG.FALLBACK


def test_fund_not_found_returns_fallback():
    bot = Chatbot()
    resp = bot.answer("How many holdings for Nonexistent Fund")
    assert resp == CONFIG.FALLBACK


def test_valid_questions():
    bot = Chatbot()
    holdings = load_holdings()
    if holdings is None or holdings.empty or "PortfolioName" not in holdings.columns:
        pytest.skip("holdings.csv missing required columns for chatbot tests")
    portfolio_hold = str(holdings["PortfolioName"].dropna().astype(str).iloc[0])

    r1 = bot.answer(f"Total holdings for {portfolio_hold}")
    assert isinstance(r1, str)
    assert portfolio_hold.lower().strip() in r1.lower()
    assert "hold" in r1.lower()
    assert any(c.isdigit() for c in r1)

    # trades related tests use trades.csv if present
    trades_path = Path(CONFIG.DATA_DIR) / "trades.csv"
    try:
        trades = pd.read_csv(trades_path)
    except Exception:
        trades = pd.DataFrame()

    if trades is None or trades.empty or "PortfolioName" not in trades.columns:
        pytest.skip("trades.csv missing; skipping trades-related chatbot assertions")

    portfolio_trades = str(trades["PortfolioName"].dropna().astype(str).iloc[0])
    r2 = bot.answer(f"How many trades for {portfolio_trades}")
    assert isinstance(r2, str)
    assert portfolio_trades.lower().strip() in r2.lower()
    # ensure the response mentions trades and contains at least one digit
    low = r2.lower()
    assert "trade" in low
    assert any(c.isdigit() for c in r2)

    r3 = bot.answer(f"Buy vs Sell counts for {portfolio_trades}")
    assert isinstance(r3, str)
    low3 = r3.lower()
    assert "buy" in low3 and "sell" in low3
    assert any(c.isdigit() for c in r3)
