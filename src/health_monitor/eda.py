import pandas as pd
import plotly.express as px

REQUIRED_COLS = [
    "WTKG3",
    "HTM4",
    "_BMI5",
    "_TOTINDA",
    "_SMOKER3",
    "_RACEGR3",
    "_SEX",
    "_FRUTSU1",
    "_VEGESU1",
    "_DRNKWK3",
    "_AGE80",
    "MENTHLTH",
    "PHYSHLTH",
    "SLEPTIM1",
    "ECIGNOW3",
    "_HLTHPL2",
    "MEDCOST1",
    "_EDUCAG",
    "INCOME3",
    "CHECKUP1",
    "PERSDOC3",
    "_URBSTAT",
    "QSTLANG",
    "DIABETE4",
    "DIABAGE4",
    "DIABTYPE",
    "INSULIN1",
    "PREGNANT",
    "_LLCPWT",
    "_STSTR",
    "_PSU",
    "_STATE",
]

CATEGORICAL_COLS = [
    "_TOTINDA",
    "_SMOKER3",
    "_RACEGR3",
    "_SEX",
    "ECIGNOW3",
    "_HLTHPL2",
    "MEDCOST1",
    "_EDUCAG",
    "INCOME3",
    "CHECKUP1",
    "PERSDOC3",
    "_URBSTAT",
    "QSTLANG",
    "DIABETE4",
    "DIABTYPE",
    "INSULIN1",
    "PREGNANT",
]

CATEGORICAL_COLS_RENAMED = [
    "physical_activity_past_30d",
    "smoker_status",
    "race_ethnicity",
    "sex",
    "ecig_use",
    "has_health_insurance",
    "could_not_afford_doctor",
    "education_level",
    "income_level",
    "time_since_last_checkup",
    "has_personal_doctor",
    "urban_rural",
    "survey_language",
    "diabetes_ever_told",
    "diabetes_type",
    "taking_insulin",
]


def validate_columns(df: pd.DataFrame) -> pd.DataFrame:

    missing_cols = [col for col in REQUIRED_COLS if col not in df.columns]

    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    return df[REQUIRED_COLS].copy()


def full_view(
    df: pd.DataFrame, column: str, target: str = "diabetes_ever_told"
) -> None:

    missing_count = df[column].isna().sum()
    missing_percent = missing_count / len(df[column]) * 100

    print(f"Column: {column}")
    print(f"data type: {df[column].dtype}")
    print(f"Missing: {missing_count} ({missing_percent:.2f}%)")
    print(df[column].describe())

    plot_df = df[[column, target]].copy()
    plot_df[target] = plot_df[target].astype("string").fillna("Unknown")

    if isinstance(df[column].dtype, pd.CategoricalDtype):
        plot_df[column] = plot_df[column].astype("string").fillna("Unknown")

        print("\nCounts per category:")
        print(plot_df[column].value_counts())

        counts = plot_df.groupby([column, target]).size().reset_index(name="count")
        totals = counts.groupby(column)["count"].transform("sum")
        counts["percent"] = counts["count"] / totals * 100

        bar = px.bar(
            counts,
            x=column,
            y="percent",
            color=target,
            barmode="stack",
            title=f"Diabetes status within each {column} category",
            labels={"percent": "% of category"},
        )
        bar.show()

    elif pd.api.types.is_numeric_dtype(df[column]):
        plot_df = plot_df.dropna(subset=[column])

        histogram = px.histogram(
            plot_df,
            x=column,
            color=target,
            barmode="overlay",
            histnorm="percent",
            opacity=0.6,
            title=f"Distribution of {column} by diabetes status",
        )
        histogram.show()

        box_plot = px.box(
            plot_df,
            x=target,
            y=column,
            color=target,
            title=f"{column} by diabetes status",
        )
        box_plot.show()

    else:
        print(f"Unable to plot {df[column].dtype}")
