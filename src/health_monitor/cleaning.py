from pathlib import Path

import numpy as np
import pandas as pd

from health_monitor import constants, schema

REQUIRED_COLS = schema.REQUIRED_COLS


def validate_columns(df: pd.DataFrame) -> pd.DataFrame:

    missing_cols = [col for col in REQUIRED_COLS if col not in df.columns]

    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    return df[REQUIRED_COLS].copy()


def summarise_column(df: pd.DataFrame, col: str) -> None:
    """Print missing count and range for numeric columns or unique values
    for categorical columns."""

    column = df[col].copy()

    if col in schema.CATEGORICAL_COLS_RENAMED:
        column = df[col].astype("category")

    missing = column.isna().sum()
    print(f"\n{col} missing: {missing:,} ({missing / len(column):.2%})\n")
    print(column.describe())

    if isinstance(column.dtype, pd.CategoricalDtype):
        print(column.value_counts(dropna=False).sort_index())
    print()


def rename_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Rename columns to more descriptive names."""
    rename_dict = schema.RENAME_COLS_DICT
    return df.rename(columns=rename_dict)


def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Perform data cleaning on the DataFrame."""

    df = validate_columns(df)

    columns = schema.REQUIRED_COLS

    df = df[columns]
    df = rename_columns(df)

    df = df.mask(df.abs() < 1e-10, 0)

    divide_by_100 = [
        "weight_kg",
        "height_m",
        "bmi",
        "fruit_per_day",
        "vegetables_per_day",
        "alcohol_drinks_per_week",
    ]
    df[divide_by_100] = df[divide_by_100] / 100

    # bmi

    cdc_bmi_missing = df["bmi"].isna()
    df["bmi"] = df["weight_kg"] / (df["height_m"] ** 2)
    df.loc[cdc_bmi_missing, "bmi"] = np.nan

    # physical_activity_past_30d

    df["physical_activity_past_30d"] = df["physical_activity_past_30d"].replace(
        9, np.nan
    )
    df["physical_activity_past_30d"] = df["physical_activity_past_30d"].replace(2, 0)

    # smoker_status

    df["smoker_status"] = df["smoker_status"].replace(9, np.nan)

    # race_ethnicity

    df["race_ethnicity"] = df["race_ethnicity"].replace(9, np.nan)

    # sex

    df["sex"] = df["sex"].replace(2, 0)

    # age_imputed

    df["age_imputed"] = (df["age_imputed"] == 14).astype(int)

    # fruit_per_day

    df.loc[df["fruit_per_day"] > 16, "fruit_per_day"] = np.nan

    # vegetables_per_day

    df.loc[df["vegetables_per_day"] > 23, "vegetables_per_day"] = np.nan

    # alcohol_drinks_per_week

    df["alcohol_drinks_per_week"] = df["alcohol_drinks_per_week"].replace(999, np.nan)
    df.loc[df["alcohol_drinks_per_week"] > 150, "alcohol_drinks_per_week"] = np.nan

    # poor_mental_health_days

    df["poor_mental_health_days"] = df["poor_mental_health_days"].replace(
        [77, 99], np.nan
    )
    df["poor_mental_health_days"] = df["poor_mental_health_days"].replace(88, 0)

    # poor_physical_health_days

    df["poor_physical_health_days"] = df["poor_physical_health_days"].replace(
        [77, 99], np.nan
    )
    df["poor_physical_health_days"] = df["poor_physical_health_days"].replace(88, 0)

    # sleep_hours

    df["sleep_hours"] = df["sleep_hours"].replace([77, 99], np.nan)

    # ecig_use

    df["ecig_use"] = df["ecig_use"].replace([7, 9], np.nan)

    # has_health_insurance

    df["has_health_insurance"] = df["has_health_insurance"].replace(9, np.nan)
    df["has_health_insurance"] = df["has_health_insurance"].replace(2, 0)

    # could_not_afford_doctor

    df["could_not_afford_doctor"] = df["could_not_afford_doctor"].replace(
        [7, 9], np.nan
    )
    df["could_not_afford_doctor"] = df["could_not_afford_doctor"].replace(2, 0)

    # education_level

    df["education_level"] = df["education_level"].replace(9, np.nan)

    # income_level

    df["income_level"] = df["income_level"].replace([77, 99], np.nan)

    # time_since_last_checkup

    df["time_since_last_checkup"] = df["time_since_last_checkup"].replace(
        [7, 9], np.nan
    )
    df["time_since_last_checkup"] = df["time_since_last_checkup"].replace(8, 5)

    # has_personal_doctor

    df["has_personal_doctor"] = df["has_personal_doctor"].replace([7, 9], np.nan)

    # diabetes_ever_told - Target Variable

    df["diabetes_ever_told"] = df["diabetes_ever_told"].replace([2, 3, 4], 0)

    # diabetes_type

    df["diabetes_type"] = df["diabetes_type"].replace([7, 9], np.nan)

    # filtering

    clean_df, flow = filter_rows(df)

    categorical_columns = schema.CATEGORICAL_COLS_RENAMED

    clean_df[categorical_columns] = clean_df[categorical_columns].astype("category")
    clean_df = clean_df[schema.CLEAN_COLS]

    for col in clean_df.select_dtypes(include="category").columns:
        clean_df[col] = clean_df[col].cat.remove_unused_categories()

    return clean_df, flow


def filter_rows(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Apply row exclusions in order and record how many rows each removes.

    Returns the filtered DataFrame and an exclusion flow table.
    """
    exclusions = [
        (
            "Target missing, don't know or refused",
            df["diabetes_ever_told"].isin([0, 1]),
        ),
        (
            "Currently pregnant",
            df["pregnant"] != 1,
        ),
        (
            "Type 1 diabetes and taking insulin",
            ~((df["diabetes_type"] == 1) & (df["taking_insulin"] == 1)),
        ),
    ]

    keep = pd.Series(True, index=df.index)
    steps = [
        {
            "step": "Raw BRFSS 2025",
            "removed": 0,
            "rows": len(df),
            "positives": int((df["diabetes_ever_told"] == 1).sum()),
        }
    ]

    for name, condition in exclusions:
        removed = int((keep & ~condition).sum())  # only rows not already removed
        keep &= condition
        steps.append(
            {
                "step": f"Removed: {name}",
                "removed": removed,
                "rows": int(keep.sum()),
                "positives": int((df.loc[keep, "diabetes_ever_told"] == 1).sum()),
            }
        )

    flow = pd.DataFrame(steps)
    flow["positive_pct"] = (flow["positives"] / flow["rows"] * 100).round(2)

    return df[keep].copy(), flow


def missing_report(df: pd.DataFrame) -> pd.DataFrame:
    """Count and percentage of missing values per column"""
    missing = df.isna().sum()
    return pd.DataFrame(
        {
            "missing": missing,
            "missing_pct": (missing / len(df) * 100).round(2),
        }
    ).sort_values("missing", ascending=False)


def save_report(report: pd.DataFrame, name: str, index: bool = False) -> Path:
    """Save a report table as CSV and return its path."""
    out_dir = constants.REPORTS_DIR / "cleaning"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{name}.csv"
    report.to_csv(path, index=index)
    return path
