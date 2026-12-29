select id, name, city, state, rating
from read_csv('../data/hospitals.csv', all_varchar = true)
where rating <> 'Not Available'
