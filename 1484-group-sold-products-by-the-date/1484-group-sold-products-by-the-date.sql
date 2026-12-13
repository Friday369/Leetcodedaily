# Write your MySQL query statement below

WITH cte AS(
    SELECT DISTINCT sell_date,product
    FROM Activities
),

cte2 AS(
    SELECT sell_date,product,
    ROW_NUMBER() OVER (PARTITION BY sell_date ORDER BY product) AS no_sold
    FROM cte
)
SELECT sell_date, 
MAX(no_sold) AS num_sold,
GROUP_CONCAT(product ORDER BY product) AS products
FROM cte2
GROUP BY sell_date
ORDER BY sell_date
