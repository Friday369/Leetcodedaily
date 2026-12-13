WITH secondhighest AS (
    SELECT id,
           salary AS SecondHighestSalary,
           DENSE_RANK() OVER (ORDER BY salary DESC) AS rankd
    FROM Employee
)
SELECT (
    SELECT SecondHighestSalary
    FROM secondhighest
    WHERE rankd = 2
    LIMIT 1
) AS SecondHighestSalary;