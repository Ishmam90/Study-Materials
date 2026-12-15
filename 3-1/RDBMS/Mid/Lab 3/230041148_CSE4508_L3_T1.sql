--seed : 34047

--Task 1 (a)
--course_id, instructor_id
--instructor_id accepts null and it means no instructor is assigned to it

--Task 1 (b)
SELECT c.course_title, COALESCE(i.instructor_name, 'unassigned') AS instructor_name, s.semester, s.session_year
FROM section AS s
JOIN course AS c ON c.course_id = s.course_id
LEFT JOIN instructor as i ON i.instructor_id = s.instructor_id
ORDER BY c.course_title;