-- Write your query below
SELECT
    DISTINCT c.title
FROM tv_program t
LEFT JOIN content c
ON t.content_id = c.content_id
WHERE c.kids_content = 'Y' AND c.content_type = 'Movies'
AND t.program_date LIKE '2020-06%'