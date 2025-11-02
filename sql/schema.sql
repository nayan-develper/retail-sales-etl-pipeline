-- Create tables for the retail ETL pipeline

-- Sales table
CREATE TABLE IF NOT EXISTS sales (
    transaction_id VARCHAR(16) PRIMARY KEY,
    date DATE,
    customer_id VARCHAR(16),
    product_id VARCHAR(16),
    quantity INTEGER,
    unit_price DECIMAL(10,2),
    total_amount DECIMAL(10,2),
    revenue DECIMAL(10,2)
);