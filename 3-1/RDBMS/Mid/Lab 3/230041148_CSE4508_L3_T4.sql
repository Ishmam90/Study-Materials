--seed : 34047

--Task 4
CREATE OR REPLACE VIEW student_activity AS
SELECT s.student_id, s.student_name, COUNT(e.enrollment_id) AS total_enrollment, COALESCE(SUM(f.amount), 0) AS total_paid
FROM student s
LEFT JOIN enrollment e ON e.student_id = s.student_id
LEFT JOIN fee_payment f ON f.student_id = s.student_id
GROUP BY s.student_id;

INSERT INTO student_activity(student_id, student_name, total_enrollment, total_paid)
VALUES(230041148, 'Ishmam', 100, 2348.00);

--ERROR:  cannot insert into view "student_activity"
--DETAIL:  Views containing GROUP BY are not automatically updatable.
--HINT:  To enable inserting into the view, provide an INSTEAD OF INSERT trigger or an unconditional ON INSERT DO INSTEAD rule.