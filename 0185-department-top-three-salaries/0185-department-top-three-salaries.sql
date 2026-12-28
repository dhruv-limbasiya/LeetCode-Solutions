with cte as (
    select 
        d.name as Department,
        e.name as Employee,
        e.salary,
        dense_rank() over (partition by d.name order by e.salary DESC) as rnk
    from department d
    join employee e
    on d.id = e.departmentid
)

select 
    Department,
    Employee,
    Salary
from cte 
where rnk = 1 or rnk = 2 or rnk = 3;