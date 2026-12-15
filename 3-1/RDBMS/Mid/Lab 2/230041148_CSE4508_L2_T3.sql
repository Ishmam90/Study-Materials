--seed : 333441

--Task 3
SELECT instructor_id, instructor_name, salary AS current_salary
FROM   instructor
ORDER  BY salary, instructor_id
LIMIT  1;

UPDATE instructor
SET    salary = salary + salary * 0.1
WHERE  instructor_id = (SELECT instructor_id 
                        FROM   instructor
                        ORDER  BY salary, instructor_id
                        LIMIT  1)
RETURNING instructor_id, instructor_name, dept_id, salary AS new_salary;