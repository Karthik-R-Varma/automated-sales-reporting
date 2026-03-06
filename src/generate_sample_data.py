import pandas as pd
import numpy as np
import os

np.random.seed(42)

def generate_sales_data(num_days=90):
    dates = pd.date_range(end=pd.Timestamp.today(), periods=num_days)

    regions = ["North", "South", "East", "West"]
    products = ["Product_A", "Product_B", "Product_C"]
    salespersons = ["Alice", "Bob", "Charlie", "David", "Eva"]

    data = []

    for date in dates:
        for region in regions:
            for product in products:
                salesperson = np.random.choice(salespersons)
                revenue = np.random.randint(2000, 10000)
                target = np.random.randint(5000, 12000)
                units_sold = np.random.randint(10, 100)

                data.append([
                    date,
                    region,
                    product,
                    salesperson,
                    revenue,
                    target,
                    units_sold
                ])

    columns = [
        "Date",
        "Region",
        "Product",
        "Salesperson",
        "Revenue",
        "Target",
        "Units_Sold"
    ]

    df = pd.DataFrame(data, columns=columns)
    return df

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(BASE_DIR, "data", "sample_sales_data.csv")

    df = generate_sales_data()
    df.to_csv(data_path, index = False)

    print("Sample sales data generated successfully.")