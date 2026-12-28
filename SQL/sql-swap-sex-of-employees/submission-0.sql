-- Write your query below
UPDATE salary
SET sex = 
    CASE
        WHEN sex LIKE 'm' THEN 'f'
        ELSE 'm'
    END;
SELECT * FROM  SALARY;
