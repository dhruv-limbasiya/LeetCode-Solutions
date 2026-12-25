with cte as (
    select  
        person_name,
        turn,
        sum(weight) over (order by turn) as t_weight
    from queue       
)

select 
    person_name
from cte
where t_weight <= 1000
order by turn DESC
limit 1;