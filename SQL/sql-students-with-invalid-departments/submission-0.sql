-- Write your query below
SELECT students.id, students.name
FROM students
FULL OUTER JOIN departments
ON students.department_id = departments.id
WHERE departments.id IS NULL
