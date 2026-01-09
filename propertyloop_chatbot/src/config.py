from pathlib import Path


class CONFIG:
    ROOT = Path(__file__).resolve().parents[1]
    DATA_DIR = ROOT / "data"
    HOLDINGS_PATH = DATA_DIR / "holdings.csv"
    PERFORMANCE_PATH = DATA_DIR / "performance.csv"

    # Exact fallback message required by the spec
    FALLBACK = "Sorry can not find the answer"
