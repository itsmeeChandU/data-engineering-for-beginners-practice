select h.rating, count(distinct h.id) as hospitals,
       round(avg(try_cast(r.ratio as double)), 3) as avg_excess
from read_csv('../data/readmissions.csv', all_varchar = true) r
join {{ ref('hospitals') }} h on r.id = h.id
group by h.rating
order by h.rating
