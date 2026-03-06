import os
import matplotlib.pyplot as plt


def plot_revenue_trend(daily_revenue_df, output_dir):
    """
    Creates and saves a revenue trend line chart.
    """

    plt.figure(figsize=(8, 4))
    plt.plot(daily_revenue_df["Date"], daily_revenue_df["Revenue"])
    plt.title("Daily Revenue Trend")
    plt.xlabel("Date")
    plt.ylabel("Revenue")
    plt.tight_layout()

    file_path = os.path.join(output_dir, "revenue_trend.png")
    plt.savefig(file_path)
    plt.close()

    return file_path


def plot_revenue_by_region(region_df, output_dir):
    """
    Creates and saves a region-wise revenue bar chart.
    """

    plt.figure(figsize=(6, 4))
    plt.bar(region_df["Region"], region_df["Revenue"])
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.tight_layout()

    file_path = os.path.join(output_dir, "region_revenue.png")
    plt.savefig(file_path)
    plt.close()

    return file_path