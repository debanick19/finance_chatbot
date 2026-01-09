from .config import CONFIG


def validate_fund_in_df(fund: str, df) -> bool:
    if df is None or df.empty:
        return False
    if "fund" not in df.columns:
        return False
    return any(df["fund"].str.strip().str.lower() == fund.strip().lower())


def enforce_fallback():
    return CONFIG.FALLBACK
