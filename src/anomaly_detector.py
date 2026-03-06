import pandas as pd
import numpy as np


def flag_underperforming_regions(region_df, threshold=90):
    """
    Flags regions below achievement threshold %
    """
    underperforming = region_df[
        region_df["Achievement (%)"] < threshold
    ].copy()

    return underperforming


def flag_underperforming_salespersons(df, threshold=50000):
    """
    Flags salespersons with revenue below threshold
    """
    salesperson_summary = (
        df.groupby("Salesperson")["Revenue"]
        .sum()
        .reset_index()
    )

    low_performers = salesperson_summary[
        salesperson_summary["Revenue"] < threshold
    ].copy()

    return low_performers


def detect_revenue_anomalies(df):
    """
    Detects daily revenue anomalies using z-score method
    """
    daily_revenue = (
        df.groupby("Date")["Revenue"]
        .sum()
        .reset_index()
    )

    mean = daily_revenue["Revenue"].mean()
    std = daily_revenue["Revenue"].std()

    daily_revenue["Z_Score"] = (
        (daily_revenue["Revenue"] - mean) / std
    )

    anomalies = daily_revenue[
        np.abs(daily_revenue["Z_Score"]) > 2
    ].copy()

    return anomalies