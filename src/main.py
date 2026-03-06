import os

from data_loader import load_sales_data
from kpi_calculator import calculate_overall_kpis, revenue_by_region
from anomaly_detector import (
    flag_underperforming_regions,
    detect_revenue_anomalies
)
from chart_generator import (
    plot_revenue_trend,
    plot_revenue_by_region
)
from report_generator import generate_report


def main():

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    data_path = os.path.join(BASE_DIR, "data", "sample_sales_data.csv")
    reports_dir = os.path.join(BASE_DIR, "reports")

    os.makedirs(reports_dir, exist_ok=True)

    # Load data
    df = load_sales_data(data_path)

    # Calculate KPIs
    kpis = calculate_overall_kpis(df)
    region_summary = revenue_by_region(df)

    # Detect underperformance
    underperforming_regions = flag_underperforming_regions(region_summary)

    # Detect anomalies
    anomalies = detect_revenue_anomalies(df)

    # Prepare chart data
    daily_revenue = (
        df.groupby("Date")["Revenue"]
        .sum()
        .reset_index()
    )

    # Generate charts
    trend_chart = plot_revenue_trend(daily_revenue, reports_dir)
    region_chart = plot_revenue_by_region(region_summary, reports_dir)

    chart_paths = [trend_chart, region_chart]

    # Generate report
    report_path = os.path.join(reports_dir, "sales_performance_report.pdf")

    generate_report(
        report_path,
        kpis,
        region_summary,
        anomalies,
        chart_paths
    )

    print("\nReport generated successfully!")
    print("Location:", report_path)


if __name__ == "__main__":
    main()