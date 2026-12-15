--seed : 333441

--Task 2
INSERT INTO department (dept_id, dept_name, building, budget)
VALUES (19, 'Software Engineering', 'AB2', 500000.00);

INSERT INTO instructor (instructor_id, instructor_name, dept_id, salary, hire_date, designation)
VALUES (134, 'Tariquzzaman Faisal', 19, 120000.00, '2023-01-15', 'Lecturer');

SELECT dept_id, dept_name, building, budget
FROM   department
WHERE  dept_id = 19;

SELECT instructor_id, instructor_name, dept_id, salary, hire_date, designation
FROM   instructor
WHERE  instructor_id = 134;