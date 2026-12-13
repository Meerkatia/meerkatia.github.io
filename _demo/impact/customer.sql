CREATE VIEW customer AS
SELECT customer_id, SUM(amount) AS spend
FROM orders GROUP BY customer_id;
