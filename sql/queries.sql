-- Sample queries for analyzing sales data

-- Daily sales summary
SELECT 
    date,
    COUNT(*) as total_transactions,
    SUM(quantity) as total_items_sold,
    SUM(revenue) as total_revenue
FROM sales
GROUP BY date
ORDER BY date;

-- Top selling products
SELECT 
    product_id,
    SUM(quantity) as total_quantity,
    SUM(revenue) as total_revenue
FROM sales
GROUP BY product_id
ORDER BY total_revenue DESC;