import pandas as pd

def parse_csv(file):
    try:
        return pd.read_csv(file)
    except Exception as e:
        print(f"Error: {e}")
        return None
        