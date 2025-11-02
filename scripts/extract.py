import pandas as pd
import os

def extract_sales_data():
    # Read the CSV file
    sales_data = pd.read_csv('../data/sales.csv')
    return sales_data

if __name__ == "__main__":
    sales_data = extract_sales_data()
    print("Data extraction completed successfully.")