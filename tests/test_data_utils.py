import numpy as np
import pandas as pd

from src.data_utils import clean_numeric_columns, summarize_dataframe

def test_clean_numeric_columns():
    s = pd.Series([1, -5, 3, -2, 10])
    result = clean_numeric_columns(s)
    assert result.isna().sum() == 0  # No NaN values after cleaning
    assert result.min() >= 0  # All values should be non-negative

def test_summarize_dataframe():
    df = pd.DataFrame({
        "a": [1, 2, np.nan],
        "b": [4, 5, 6]
    })
    result = summarize_dataframe(df)
    assert result["rows"] == 3
    assert result["columns"] == 2
    assert result["missing_values"] == 1