-- Write your query below
WITH test AS (
    SELECT e.left_operand, e.operator, e.right_operand, v1.value left_val, v2.value right_val
    FROM expressions e
    JOIN variables v1
    ON e.left_operand = v1.name
    JOIN variables v2 
    ON e.right_operand = v2.name
)
SELECT left_operand, operator, right_operand, 
    CASE 
        WHEN operator = '<' AND left_val < right_val THEN true
        WHEN operator = '=' AND left_val = right_val THEN true
        WHEN operator = '>' AND left_val > right_val THEN true
        ELSE false
        END value

FROM test
