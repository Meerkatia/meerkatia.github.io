-- Revenue per customer since 1995, returns left out.
SELECT
    o.o_custkey,
    count(DISTINCT o.o_orderkey) AS orders,
    sum(l.l_extendedprice * (1 - l.l_discount)) AS revenue
FROM orders o
JOIN lineitem l ON l.l_orderkey = o.o_orderkey
WHERE o.o_orderdate >= DATE '1995-01-01'
  AND l.l_returnflag <> 'R'
GROUP BY o.o_custkey;
