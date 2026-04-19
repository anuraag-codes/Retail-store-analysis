
CREATE TABLE sales_data (
    order_id    INT PRIMARY KEY,
    order_date  DATE,
    city        VARCHAR(50),
    product     VARCHAR(100),
    category    VARCHAR(50),
    quantity    INT,
    price       DECIMAL(10,2)
);

INSERT INTO sales_data VALUES
(1001, '2025-01-10', 'Pune',   'Laptop',     'Electronics',  2, 50000),
(1002, '2025-01-11', 'Mumbai', 'Mobile',     'Electronics',  3, 20000),
(1003, '2025-01-11', 'Pune',   'Headphones', 'Accessories',  5,  2000),
(1004, '2025-01-12', 'Nagpur', 'Keyboard',   'Accessories',  4,  1500),
(1005, '2025-01-13', 'Mumbai', 'Laptop',     'Electronics',  1, 50000);


SELECT * FROM sales_data;


SELECT SUM(quantity * price) AS total_revenue
FROM sales_data;

SELECT product,
       SUM(quantity) AS total_quantity_sold
FROM sales_data
GROUP BY product
ORDER BY total_quantity_sold DESC
LIMIT 1;


SELECT city,
       SUM(quantity * price) AS total_revenue
FROM sales_data
GROUP BY city
ORDER BY total_revenue DESC;



SELECT category,
       SUM(quantity * price) AS category_revenue
FROM sales_data
GROUP BY category
ORDER BY category_revenue DESC;


SELECT order_id,
       order_date,
       city,
       product,
       (quantity * price) AS order_value
FROM sales_data
ORDER BY order_value DESC
LIMIT 1;



SELECT AVG(price) AS average_price
FROM sales_data;
