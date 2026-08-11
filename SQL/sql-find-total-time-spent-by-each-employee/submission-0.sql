-- Write your query below
SELECT 
event_day as day,
emp_id,
SUM(out_time) - SUM(in_time) AS total_time
FROM employees
Group by emp_id, event_day;