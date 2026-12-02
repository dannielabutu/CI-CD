import pandas as pd
import numpy as np

def clean_numeric_columns(series: pd.Series) -> pd.Series:
    cleaned  = series.mask(series < 0)
    return cleaned.fillna(cleaned.median())

def summarize_dataframe(df: pd.DataFrame) -> dict:
    """
    Summarizes a pandas DataFrame by providing basic statistics for each column.

    Parameters:
    df (pd.DataFrame): The input pandas DataFrame to be summarized.

    Returns:
    dict: A dictionary containing summary statistics for each column.
    """
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isna().sum().sum()),
    }