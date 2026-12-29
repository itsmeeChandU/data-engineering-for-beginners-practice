import csv

counts = {}
with open("hospitals.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        name = row["State"]
        counts[name] = counts.get(name, 0) + 1
print(counts)
