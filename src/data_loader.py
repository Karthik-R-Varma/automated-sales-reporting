import pandas as pd


REQUIRED_COLUMNS = [
    "Date",
    "Region",
    "Product",
    "Salesperson",
    "Revenue",
    "Target",
    "Units_Sold"
]


def load_sales_data(file_path):
    """
    Loads sales data and performs basic validation and cleaning.
    """

    df = pd.read_csv(file_path)

    # Validate required columns
    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"])

    # Ensure numeric columns are numeric
    numeric_cols = ["Revenue", "Target", "Units_Sold"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop rows with missing critical values
    df = df.dropna(subset=numeric_cols)

    return df