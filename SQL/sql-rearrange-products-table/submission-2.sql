-- Write your query below
WITH window_f AS (
SELECT 
    product_id, 'store1' AS store, store1 AS price
FROM products

UNION ALL

SELECT 
    product_id, 'store2' AS store, store2 AS price
FROM products

UNION ALL

SELECT 
    product_id, 'store3' AS store, store3 AS price
FROM products
)

SELECT product_id, store, price
FROM window_f
WHERE price is not NULL