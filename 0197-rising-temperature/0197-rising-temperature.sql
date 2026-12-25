with cte as (
    select 
        id,
        lag(temperature, 1) over (order by recordDate) as prev,
        lag(recordDate , 1) over (order by recordDate) as prev_date
    from weather 
)

select distinct
    w.id as Id
from weather w
join cte c
on w.id = c.id
where w.temperature  > c.prev and datediff(w.recordDate , prev_date) = 1; 