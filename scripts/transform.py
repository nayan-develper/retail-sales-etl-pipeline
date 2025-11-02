import pandas as pd
from extract import extract_sales_data

def transform_sales_data(sales_data):
    # Add revenue calculation
    sales_data['revenue'] = sales_data['quantity'] * sales_data['unit_price']
    
    # Convert date column to datetime
    sales_data['date'] = pd.to_datetime(sales_data['date'])
    
    return sales_data

if __name__ == "__main__":
    # Extract data
    raw_data = extract_sales_data()
    
    # Transform data
    transformed_data = transform_sales_data(raw_data)
    print("Data transformation completed successfully.")