--seed : 34047

--Task 2
SELECT d.dept_name, COUNT(*) AS instructor_count, ROUND(AVG(i.salary), 2) AS avg_salary
FROM department AS d
JOIN instructor AS i ON i.dept_id = d.dept_id
GROUP BY d.dept_id, d.dept_name
HAVING AVG(i.salary) > (SELECT AVG(salary) FROM instructor)
ORDER BY avg_salary DESC;