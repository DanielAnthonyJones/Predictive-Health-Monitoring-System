import pandas as pd
import plotly.express as px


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
