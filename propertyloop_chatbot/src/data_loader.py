import pandas as pd
from .config import CONFIG


def _safe_read(path):
    try:
        df = pd.read_csv(path)
        return df
    except FileNotFoundError:
        return pd.DataFrame()
    except pd.errors.EmptyDataError:
        return pd.DataFrame()
    except Exception:
        return pd.DataFrame()


def load_holdings():
    return _safe_read(CONFIG.HOLDINGS_PATH)


def load_performance():
    return _safe_read(CONFIG.PERFORMANCE_PATH)
