import pandas as pd

NUMERIC_AS_TEXT = ["MonthlyCharges", "TotalCharges"]

def load_clean(path, id_column: str) -> pd.DataFrame:
    df = pd.read_csv(path).drop(columns=[id_column])
    for col in NUMERIC_AS_TEXT:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df