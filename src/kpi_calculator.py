import pandas as pd


def calculate_overall_kpis(df):
    total_revenue = df["Revenue"].sum()
    total_target = df["Target"].sum()
    achievement_pct = (total_revenue / total_target) * 100

    return {
        "Total Revenue": round(total_revenue, 2),
        "Total Target": round(total_target, 2),
        "Target Achievement (%)": round(achievement_pct, 2)
    }


def revenue_by_region(df):
    region_summary = (
        df.groupby("Region")[["Revenue", "Target"]]
        .sum()
        .reset_index()
    )

    region_summary["Achievement (%)"] = (
        region_summary["Revenue"] / region_summary["Target"]
    ) * 100

    return region_summary.sort_values(by="Revenue", ascending=False)


def revenue_by_product(df):
    product_summary = (
        df.groupby("Product")["Revenue"]
        .sum()
        .reset_index()
        .sort_values(by="Revenue", ascending=False)
    )

    return product_summary


def revenue_by_salesperson(df):
    salesperson_summary = (
        df.groupby("Salesperson")["Revenue"]
        .sum()
        .reset_index()
        .sort_values(by="Revenue", ascending=False)
    )

    return salesperson_summary