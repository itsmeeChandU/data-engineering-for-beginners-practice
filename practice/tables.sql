-- The tables that the query tool shows.
-- query.py runs this file once, when course.duckdb doesn't exist yet.
-- You may read it, and you don't have to. "python query.py fresh" builds everything again.

-- ===== Real data (sources in SOURCES.md) =====

create table hospitals as
select * from read_csv('data/hospitals.csv', all_varchar = true);

-- eight real rows of hospitals
create table sample as
select h.id, h.name, h.city, h.state, h.rating
from hospitals h
join (values (1, '050380'), (2, '150042'), (3, '360134'), (4, '390173'),
             (5, '150017'), (6, '181323'), (7, '150072'), (8, '140185')) as pick(place, id)
  on pick.id = h.id
order by pick.place;

create table quakes as
select * from read_csv('data/quakes.csv', all_varchar = true);

create table readmissions as
select * from read_csv('data/readmissions.csv', all_varchar = true);

-- one line for each hospital: patients, and how many of them came back within thirty days
create table readmission_totals as
select id, any_value(name) as name, state,
       sum(try_cast(discharges as integer)) as patients,
       sum(try_cast(readmissions as integer)) as back
from readmissions
group by id, state
order by id;

-- ===== Invented tables for the small tasks =====

create table library_cards (card integer, name varchar);
insert into library_cards values
  (301, 'Aylin'), (302, 'Bruno'), (303, 'Clara'), (304, 'Dimitri'), (305, 'Clara'),
  (306, 'Esme'), (304, 'Dimitri'), (307, 'Farah'), (308, 'Bruno');

create table survey (person varchar, answer integer);
insert into survey values
  ('Ari', 4), ('Bea', null), ('Cem', 0), ('Dora', 5), ('Eli', null), ('Fay', 3), ('Gil', null);

create table bus_trips (trip_id integer, line varchar, minutes varchar);
insert into bus_trips values
  (1, 'Blue', '22'), (2, 'Blue', '25'), (3, 'Green', '40'), (4, 'Blue', 'No time'),
  (5, 'Green', 'No time'), (6, 'Red', '18'), (7, 'Blue', '19'), (8, 'Red', '21'),
  (9, 'Green', 'No time'), (10, 'Red', '24'), (11, 'Green', 'No time'), (12, 'Red', '17');

-- the same trips, with the minutes already turned into numbers
create table bus_minutes as
select trip_id, line, cast(nullif(minutes, 'No time') as integer) as minutes
from bus_trips;

create table cinema (ticket_no integer, seat varchar, kind varchar);
insert into cinema values
  (4104, 'B7', 'single'), (4105, 'C1', 'single'), (4106, 'C2', 'single'),
  (4107, 'C5', 'pair'), (4107, 'C6', 'pair'), (4108, 'E3', 'single');

create table loans (loan_id integer, branch varchar, item varchar, days varchar);
insert into loans values
  (1001, 'Riverside', 'book', '14'), (1002, 'Riverside', 'film', '3'),
  (1003, 'Riverside', 'book', '21'), (1004, 'Riverside', 'book', 'still out'),
  (1005, 'Riverside', 'book', '9'), (1006, 'Riverside', 'film', '5'),
  (1007, 'Riverside', 'book', '16'), (1008, 'Riverside', 'book', 'still out'),
  (1009, 'Old Town', 'book', '7'), (1010, 'Old Town', 'book', '12'),
  (1011, 'Old Town', 'film', '2'), (1012, 'Old Town', 'book', 'still out'),
  (1013, 'Old Town', 'book', 'still out'), (1014, 'Old Town', 'book', 'still out'),
  (1015, 'Old Town', 'film', 'still out'), (1016, 'Old Town', 'book', '8'),
  (1017, 'Hillcrest', 'book', '20'), (1018, 'Hillcrest', 'book', '18'),
  (1019, 'Hillcrest', 'film', '4'), (1020, 'Hillcrest', 'book', '25'),
  (1021, 'Hillcrest', 'book', '15'), (1022, 'Hillcrest', 'book', '22'),
  (1023, 'Hillcrest', 'film', '6'), (1024, 'Hillcrest', 'book', '19');

create table buyers (name varchar, points integer);
insert into buyers values ('Ida', 10), ('Jonas', 40), ('Kaya', 70);

create table purchases (purchase_no integer, name varchar);
insert into purchases values
  (1, 'Ida'), (2, 'Ida'), (3, 'Ida'), (4, 'Ida'), (5, 'Ida'), (6, 'Jonas'), (7, 'Jonas');

create table rents (flat varchar, rent integer);
insert into rents values
  ('A', 950), ('B', 1100), ('C', 1150), ('D', 1200), ('E', 1300), ('F', 1450), ('G', 4800);

create table repair_customers (customer_no integer, name varchar, village varchar);
insert into repair_customers values
  (21, 'Lars', 'Norrby'), (22, 'Mina', 'Eastwick'), (23, 'Noor', 'Norrby'),
  (22, 'Mina', 'Eastwick'), (24, 'Otto', 'Eastwick'), (25, 'Pia', 'Norrby');

create table repairs (repair_no integer, customer_no integer, euros integer);
insert into repairs values
  (1, 21, 45), (2, 22, 120), (3, 22, 15), (4, 23, 60), (5, null, 20),
  (6, 21, 35), (7, 25, 80), (8, 27, 50), (9, 23, 10), (10, 22, 65);

create table trip_log (day date, driver varchar, hospital varchar, miles integer);
insert into trip_log values
  (date '2026-03-02', 'Dele', 'Lakeland Community Hospital', 64),
  (date '2026-03-02', 'Ruth', 'Bullock County Hospital', 41),
  (date '2026-03-03', 'Dele', 'Monroe County Hospital', 88),
  (date '2026-03-04', 'Ruth', 'Bullock County Hospital', 41);

create table addresses (customer varchar, street varchar, since date);
insert into addresses values
  ('Vera', 'Mill Lane 4', date '2024-05-01'), ('Vera', 'Harbour Street 11', date '2026-02-15'),
  ('Wim', 'Station Road 2', date '2025-09-01'),
  ('Xenia', 'Park View 8', date '2023-01-10'), ('Xenia', 'Hill Road 30', date '2025-06-01'),
  ('Xenia', 'Hill Road 3', date '2025-06-01');

create table grace_sales (month date, sold decimal(8, 2));
insert into grace_sales values
  (date '2026-09-01', 4402.75), (date '2026-07-01', 4210.00), (date '2026-11-01', 5120.00),
  (date '2026-08-01', 3985.50), (date '2026-10-01', 4402.75);

create table boot_prices (valid_from date, price decimal(6, 2));
insert into boot_prices values
  (date '2026-01-01', 95.00), (date '2026-04-01', 100.00), (date '2026-09-01', 110.00);

create table boot_orders (order_no integer, day date);
insert into boot_orders values
  (2101, date '2026-03-14'), (2102, date '2026-08-31'),
  (2103, date '2026-09-01'), (2104, date '2026-10-20');

create table messages (arrived integer, payment_no integer, thing varchar, dollars decimal(6, 2));
insert into messages values
  (1, 201, 'hat', 25.00), (2, 202, 'coat', 140.00), (3, 203, 'belt', 30.00),
  (4, 202, 'coat', 140.00), (5, 204, 'belt', 30.00), (6, 205, 'socks', 12.50);

-- what the sender says it has sent that day
create table sender_list (payment_no integer, dollars decimal(6, 2));
insert into sender_list values
  (201, 25.00), (202, 140.00), (203, 30.00), (204, 30.00), (205, 12.50), (206, 75.00);

-- a swimming pool, closed on Mondays; week from Monday 4 to Sunday 10 May 2026
create table pool_visits (visit_no integer, day date);
insert into pool_visits
select row_number() over (order by d.day, n.n), d.day
from (values (date '2026-05-05', 31), (date '2026-05-06', 44), (date '2026-05-07', 28),
             (date '2026-05-08', 52), (date '2026-05-10', 97)) as d(day, visits)
join (select unnest(range(1, 98)) as n) as n on n.n <= d.visits;

-- a kiosk's till for November 2026: the day a row belongs to, and the day it arrived
create table kiosk_till (row_no varchar, paid_on date, arrived_on date, euros decimal(6, 2));
insert into kiosk_till
select 'k' || strftime(day, '%d') || '-' || n, day, day,
       cast(12 + (day_no * 7 + n * 5) % 11 as decimal(6, 2))
from (select cast(unnest(generate_series(date '2026-11-01', date '2026-11-30', interval 1 day)) as date) as day,
             unnest(range(1, 31)) as day_no) days
cross join (select unnest(range(1, 4)) as n) rows_a_day
where dayname(day) <> 'Sunday';
insert into kiosk_till values
  ('k-refund-1', date '2026-11-17', date '2026-11-19', -6.00),
  ('k-refund-2', date '2026-11-10', date '2026-11-16', -8.00),
  ('k-party', date '2026-11-22', date '2026-11-27', 90.00);

-- our copy of that till, made every night by a load that goes back two days
create table kiosk_copy as
select row_no, paid_on, euros
from kiosk_till
where arrived_on - paid_on <= 2;

create table order_log (arrived integer, line integer, order_no varchar, change varchar, state varchar);
insert into order_log values
  (1, 1, 'o-11', 'create', 'new'), (2, 2, 'o-12', 'create', 'new'), (3, 3, 'o-11', 'change', 'paid'),
  (4, 4, 'o-13', 'create', 'new'), (5, 5, 'o-12', 'delete', null), (6, 6, 'o-14', 'create', 'new'),
  (7, 7, 'o-13', 'change', 'paid'), (8, 8, 'o-14', 'delete', null), (9, 9, 'o-15', 'create', 'new'),
  (10, 6, 'o-14', 'create', 'new');

-- the list of kitchens for the task with the door
create table kitchens (kitchen_id varchar, name varchar);
insert into kitchens values
  ('0412', 'The Copper Pan'), ('0418', 'Noodle Corner'), ('0425', 'Harbour Grill'), ('0431', 'Bean and Leaf');

create table kitchen_scores_today (kitchen_id varchar, score integer);
insert into kitchen_scores_today values ('0412', 4), ('0418', 3), ('0425', 5);

create table our_list (id varchar, dollars decimal(6, 2));
insert into our_list values
  ('p-101', 45.00), ('p-102', 12.50), ('p-103', 80.00), ('p-104', 30.00),
  ('p-105', 22.00), ('p-106', 18.00), ('p-107', 50.00), ('p-108', 9.50);

create table bank_list (id varchar, dollars decimal(6, 2));
insert into bank_list values
  ('p-101', 45.00), ('p-102', 12.50), ('p-103', 80.00), ('p-105', 22.00),
  ('p-106', 18.00), ('p-107', 50.00), ('p-109', 30.00);

-- ===== Invented tables for the mixed tasks =====

create table bread_van (stop_no integer, village varchar, loaves varchar);
insert into bread_van values
  (1, 'Alder', '12'), (2, 'Brook', '30'), (3, 'Alder', '16'), (4, 'Crane', '41'),
  (5, 'Brook', 'shut'), (6, 'Alder', '15'), (7, 'Brook', '26'), (8, 'Dene', '0'),
  (9, 'Alder', 'shut'), (10, 'Brook', '28'), (11, 'Dene', '9'), (12, 'Alder', '17'),
  (13, 'Dene', '11'), (14, 'Crane', 'shut'), (15, 'Brook', '24'), (16, 'Dene', '8');

create table choir_members (member_no integer, name varchar, voice varchar);
insert into choir_members values
  (1, 'Greta', 'alto'), (2, 'Hamid', 'bass'), (3, 'Iris', 'soprano'), (4, 'Jan', 'bass'),
  (5, 'Greta', 'soprano'), (6, 'Kofi', 'tenor'), (3, 'Iris', 'soprano');

create table choir_fees (receipt_no integer, member_no integer, name varchar, euros integer);
insert into choir_fees values
  (71, 1, 'Greta', 20), (72, 3, 'Iris', 20), (73, 5, 'Greta', 20), (74, 2, 'Hamid', 10),
  (75, 2, 'Hamid', 10), (76, 9, 'Lena', 20);

create table meter_readings (read_on date, kwh integer);
insert into meter_readings values
  (date '2026-04-01', 9240), (date '2026-01-01', 8100), (date '2026-03-01', 8930),
  (date '2026-02-01', 8540), (date '2026-05-01', 9470);

create table power_prices (valid_from date, valid_to date, cents_per_kwh integer);
insert into power_prices values
  (date '2025-07-01', date '2026-03-01', 30), (date '2026-03-01', date '9999-12-31', 34);

create table parcel_messages (arrived integer, message_no varchar, parcel varchar, sent_at timestamp, says varchar);
insert into parcel_messages values
  (1, 'm-1', 'A', timestamp '2026-06-08 08:00', 'collected'),
  (2, 'm-2', 'B', timestamp '2026-06-08 08:05', 'collected'),
  (3, 'm-4', 'A', timestamp '2026-06-08 14:10', 'delivered'),
  (4, 'm-3', 'A', timestamp '2026-06-08 11:30', 'on the road'),
  (5, 'm-5', 'C', timestamp '2026-06-08 08:05', 'collected'),
  (6, 'm-4', 'A', timestamp '2026-06-08 14:10', 'delivered'),
  (7, 'm-7', 'C', timestamp '2026-06-08 15:00', 'delivered');

create table bakery_sales (sale_no integer, sold_on date, arrived_on date, euros decimal(6, 2));
insert into bakery_sales
select row_number() over (order by day_no, n), date '2026-08-02' + cast(day_no as integer),
       date '2026-08-02' + cast(day_no as integer), cast(20 + (day_no * 3 + n * 4) % 9 as decimal(6, 2))
from (select unnest(range(1, 14)) as day_no) d cross join (select unnest(range(1, 3)) as n) k
where day_no not in (7);
insert into bakery_sales values
  (901, date '2026-08-04', date '2026-08-05', -5.00), (902, date '2026-08-06', date '2026-08-08', -4.00),
  (903, date '2026-08-05', date '2026-08-08', 35.00), (904, date '2026-08-03', date '2026-08-13', 60.00);

create table bakery_copy as
select sale_no, sold_on, euros from bakery_sales where arrived_on - sold_on <= 1;

create table member_log (arrived integer, line integer, member varchar, change varchar, plan varchar);
insert into member_log values
  (1, 501, 'Rosalind', 'create', 'basic'), (2, 502, 'Stefan', 'create', 'basic'),
  (3, 504, 'Rosalind', 'change', 'family'), (4, 505, 'Tilda', 'create', 'basic'),
  (5, 507, 'Stefan', 'delete', null), (6, 503, 'Stefan', 'change', 'family'),
  (7, 508, 'Tilda', 'change', 'student'), (8, 506, 'Rosalind', 'change', 'basic'),
  (9, 509, 'Tilda', 'change', 'basic');

create table shop_book (sale varchar, dollars decimal(6, 2), day date);
insert into shop_book values
  ('s-01', 20.00, date '2026-09-28'), ('s-02', 35.00, date '2026-09-28'), ('s-03', 15.00, date '2026-09-29'),
  ('s-04', 60.00, date '2026-09-29'), ('s-05', 42.00, date '2026-09-30'), ('s-06', 18.00, date '2026-09-30');

create table card_book (sale varchar, dollars decimal(6, 2), day date);
insert into card_book values
  ('s-01', 20.00, date '2026-09-28'), ('s-03', 15.00, date '2026-09-29'), ('s-04', 60.00, date '2026-09-29'),
  ('s-05', 42.01, date '2026-09-30'), ('s-06', 18.00, date '2026-09-30'), ('s-07', 35.00, date '2026-09-28');
