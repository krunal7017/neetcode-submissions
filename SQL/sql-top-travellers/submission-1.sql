-- Write your query below
select 
users.name, 
COALESCE(SUM(rides.distance), 0) AS travelled_distance
from users 
LEFT JOIN rides on users.id = rides.user_id
Group by users.name
ORDER BY travelled_distance DESC, name ASC