CREATE VIEW revenue AS
SELECT region, SUM(amount) AS total
FROM orders GROUP BY region;
