import pandas as pd

from health_monitor import constants

REQUIRED_COLS = constants.REQUIRED_COLS


def validate_columns(df: pd.DataFrame) -> pd.DataFrame:

    missing_cols = [col for col in REQUIRED_COLS if col not in df.columns]

    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    return df[REQUIRED_COLS].copy()
