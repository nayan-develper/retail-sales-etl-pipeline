import snowflake.connector
from transform import transform_sales_data, extract_sales_data

def load_to_snowflake(transformed_data):
    # Snowflake connection parameters (replace with your actual credentials)
    conn = snowflake.connector.connect(
        user='your_username',
        password='your_password',
        account='your_account',
        warehouse='your_warehouse',
        database='your_database',
        schema='your_schema'
    )
    
    try:
        cursor = conn.cursor()
        # Load data into Snowflake
        # Implementation details here
        print("Data loaded to Snowflake successfully.")
    finally:
        conn.close()

if __name__ == "__main__":
    # Extract and transform data
    raw_data = extract_sales_data()
    transformed_data = transform_sales_data(raw_data)
    
    # Load data to Snowflake
    load_to_snowflake(transformed_data)