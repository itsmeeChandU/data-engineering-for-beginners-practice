# Mixed tasks 1

After the parts "Meet the data" and "Ask a table questions". Three tasks. They don't say which idea you need. Two of them want the computer. The solutions are in [solutions/1-after-part-2.md](solutions/1-after-part-2.md).

All names and numbers are invented.

## 1. The campsite's list

Computer. A campsite sent you `practice/mixed/campsite.csv`, the arrivals of June. The owner says: "Forty-seven bookings, my best June so far!"

1. In the terminal, look at the first lines and count the lines. Finish the sentence: one row is one ...
2. Is the owner's 47 right? In the query tool you can use the file like a table: `from read_csv('mixed/campsite.csv')`.
3. Look at the rows behind whatever you find. What would you want to see before anybody deletes something?
4. How many people arrive, field by field? Write the answer so that the biggest field stands first, and so that it would stand in the same place tomorrow.

## 2. The bread van

Computer. The table `bread_van` lists the stops of a baker's van. `loaves` is how many were sold; where the shop front was closed, the driver typed "shut". The baker wants to cut one village from the tour. He says: "Dene sells nothing, and Crane is our best village, so we'll go to Crane twice."

1. Find out what an average stop in each village sells.
2. Write his two claims again, so that they say what the numbers can carry.
3. There is one 0 in the column. Does it belong with the "shut" stops?
4. How many stops should a village have had before you let it into the ranking? Write your number and your reason, and then say what happens to Crane.

## 3. Five small troubles

Paper. Five people show you what they typed and what came back. For each one, say what happened in one sentence, and give the repair.

| | Typed | Came back |
|---|---|---|
| A | `select village loaves from bread_van` | one column, called loaves, full of village names |
| B | `select * from bread_van where village = 'crane'` | 0 rows |
| C | `select village, count(*) from bread_van group by village limit 1` | Brook today, Alder yesterday |
| D | `select stop_no from bread_van where loaves = null` | 0 rows |
| E | `select village, loaves, count(*) from bread_van group by village` | an error that names loaves |

Which of the five are the dangerous ones? Say why.
