import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter


def generate_report(output_path, kpis, region_df, anomalies, chart_paths):

    styles = getSampleStyleSheet()
    elements = []

    # Title
    elements.append(Paragraph("Automated Sales Performance Report", styles['Title']))
    elements.append(Spacer(1, 20))

    # KPI Section
    elements.append(Paragraph("KPI Summary", styles['Heading2']))

    kpi_table_data = [[key, value] for key, value in kpis.items()]
    kpi_table = Table(kpi_table_data)

    elements.append(kpi_table)
    elements.append(Spacer(1, 20))

    # Charts
    elements.append(Paragraph("Performance Charts", styles['Heading2']))

    for chart in chart_paths:
        elements.append(Image(chart, width=400, height=250))
        elements.append(Spacer(1, 10))

    # Region Performance Table
    elements.append(Paragraph("Region Performance", styles['Heading2']))

    table_data = [region_df.columns.tolist()] + region_df.values.tolist()
    region_table = Table(table_data)

    elements.append(region_table)
    elements.append(Spacer(1, 20))

    # Anomaly Section
    elements.append(Paragraph("Revenue Anomalies", styles['Heading2']))

    if anomalies.empty:
        elements.append(Paragraph("No significant anomalies detected.", styles['Normal']))
    else:
        anomaly_table_data = [anomalies.columns.tolist()] + anomalies.values.tolist()
        anomaly_table = Table(anomaly_table_data)
        elements.append(anomaly_table)

    # Build PDF
    pdf = SimpleDocTemplate(output_path, pagesize=letter)
    pdf.build(elements)