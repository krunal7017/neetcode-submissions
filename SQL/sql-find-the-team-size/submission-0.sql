-- Write your query below
select employee_id, count(*) over (partition by team_id) AS team_size
FROM employee
