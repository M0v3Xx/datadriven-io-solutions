/*
--------------------------------------------------------------------------------
Task: The Crown Jewels (Asked in: FinThrive)
Platform: DataDriven.io
Difficulty: Medium
Concepts: INNER JOIN, SUM, GROUP BY, ORDER BY, LIMIT

Business Logic / Problem Statement:
Across our whole catalog and all of its sales history in transactions, we want
the products that have brought in the most money. List the top 5 by total
revenue with their names from products, biggest earner first.

Table Schema (products):
- product_id
- product_name
- category
- price
- rating
- in_stock

Table Schema (transactions):
- transaction_id
- user_id
- product_id
- quantity
- total_amount
- transaction_date
--------------------------------------------------------------------------------
*/

-- Joining products with transactions to calculate total revenue per product and return the top 5
SELECT
    p.product_name,
    SUM(t.total_amount) AS total_revenue
FROM
    products AS p
INNER JOIN
    transactions AS t ON p.product_id = t.product_id
GROUP BY
    p.product_name
ORDER BY
    total_revenue DESC
LIMIT 5
