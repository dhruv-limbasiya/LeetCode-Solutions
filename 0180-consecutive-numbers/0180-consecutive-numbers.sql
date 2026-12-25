with cte as(
    select 
        id,
        num,
        lag(num, 1) over () as prev1,
        lag(num, 2) over () as prev2
    from logs
)

select distinct 
    num as ConsecutiveNums 
from cte
where num = prev1 and num = prev2;