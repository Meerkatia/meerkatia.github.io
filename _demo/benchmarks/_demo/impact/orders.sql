CREATE VIEW orders AS
SELECT
  price AS amount,
  buyer AS customer_id,
  market AS region
FROM raw_orders;
