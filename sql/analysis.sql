SELECT
    products.category,
    SUM(sales.Sales) AS total_sales
FROM sales
JOIN products
    ON sales."Product ID" = products.product_id
GROUP BY products.category
ORDER BY total_sales DESC;

SELECT
    customers.region,
    SUM(sales.Sales) AS total_sales
FROM sales
JOIN customers
    ON sales."Customer ID" = customers.customer_id
GROUP BY customers.region
ORDER BY total_sales DESC;

SELECT
    products.product_name,
    products.category,
    SUM(sales.Sales) AS total_sales
FROM sales
JOIN products
    ON sales."Product ID" = products.product_id
GROUP BY
    products.product_name,
    products.category
ORDER BY total_sales DESC
LIMIT 5;

SELECT
    customers.region,
    products.category,
    SUM(sales.Sales) AS total_sales
FROM sales
JOIN customers
    ON sales."Customer ID" = customers.customer_id
JOIN products
    ON sales."Product ID" = products.product_id
GROUP BY
    customers.region,
    products.category
ORDER BY
    customers.region,
    total_sales DESC;