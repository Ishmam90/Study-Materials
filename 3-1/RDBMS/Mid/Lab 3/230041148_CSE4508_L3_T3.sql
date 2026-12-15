--seed : 34047

--Task 3 (NOT EXISTS)
SELECT s.student_id, s.student_name
FROM student AS s
WHERE EXISTS (SELECT 1 FROM enrollment AS e WHERE e.student_id = s.student_id)
AND NOT EXISTS (SELECT 1 FROM fee_payment AS f WHERE f.student_id = s.student_id)
ORDER BY s.student_id;

--EXCEPT
SELECT s.student_id, s.student_name
FROM student AS s
WHERE s.student_id IN (SELECT student_id FROM enrollment)
EXCEPT
SELECT s.student_id, s.student_name
FROM student AS s
WHERE s.student_id IN (SELECT student_id FROM fee_payment)
ORDER BY student_id;