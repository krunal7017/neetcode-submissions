
with frames as (
    SELECT 
        customer_id, 
        order_id, 
        order_date, 
        ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) as rn
    FROM orders

)

SELECT 
    c.name as customer_name,
    o.customer_id as customer_id,
    o.order_id as order_id,
    o.order_date as order_date

FROM orders o
JOIN customers c
ON o.customer_id = c.customer_id
WHERE (o.customer_id, o.order_id, o.order_date) IN (SELECT customer_id, order_id, order_date FROM frames WHERE rn <= 3)
ORDER BY c.name ASC, o.customer_id ASC, o.order_date DESC