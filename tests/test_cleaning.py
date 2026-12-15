import numpy as np
import pandas as pd
import pytest

from health_monitor.cleaning import validate_columns
from health_monitor.constants import REQUIRED_COLS


@pytest.fixture
def valid_df():
    test_df = {col: [1, 2] for col in REQUIRED_COLS}
    test_df["EXTRA_COL"] = [101, np.nan]
    return pd.DataFrame(test_df)


def test_returns_only_required_columns(valid_df):
    result = validate_columns(valid_df)
    assert list(result.columns) == REQUIRED_COLS


def test_drop_extra_columns(valid_df):
    result = validate_columns(valid_df)
    assert "EXTRA_COL" not in result.columns


def test_one_column_missing(valid_df):
    df = valid_df.drop(columns=["_BMI5"])
    with pytest.raises(ValueError, match="_BMI5"):
        validate_columns(df)


def test_list_every_missing_column(valid_df):
    df = valid_df.drop(columns=["_BMI5", "DIABETE4", "_LLCPWT"])
    with pytest.raises(ValueError) as error:
        validate_columns(df)
    message = str(error.value)
    for col in ["_BMI5", "DIABETE4", "_LLCPWT"]:
        assert col in message
