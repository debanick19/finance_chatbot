from src.eda_utils import print_schema, print_nulls, print_samples
from src.config import CONFIG


def run_eda():
    print("Running EDA...")
    holdings = None
    performance = None
    try:
        import pandas as pd
        holdings = pd.read_csv(CONFIG.HOLDINGS_PATH)
        performance = pd.read_csv(CONFIG.PERFORMANCE_PATH)
    except Exception as e:
        print(f"Could not load data for EDA: {e}")
        return

    print("--- Holdings Schema ---")
    print_schema(holdings)
    print("--- Holdings Nulls ---")
    print_nulls(holdings)
    print("--- Holdings Samples ---")
    print_samples(holdings)

    print("--- Performance Schema ---")
    print_schema(performance)
    print("--- Performance Nulls ---")
    print_nulls(performance)
    print("--- Performance Samples ---")
    print_samples(performance)


if __name__ == "__main__":
    run_eda()
