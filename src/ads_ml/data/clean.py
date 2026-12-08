import pandas as pd

MIN_PRICE = 500
MAX_PRICE = 200_000

MIN_YEAR = 1960
MAX_YEAR = 2027

MIN_ODOMETER = 0
MAX_ODOMETER = 350_000


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df[df["price"].between(MIN_PRICE, MAX_PRICE)]
    df = df[df["year"].between(MIN_YEAR, MAX_YEAR)]
    df = df[df["odometer"].between(MIN_ODOMETER, MAX_ODOMETER) | df["odometer"].isna()]
    df["condition"] = df["condition"].fillna("unknown")
    return df.reset_index(drop=True)
