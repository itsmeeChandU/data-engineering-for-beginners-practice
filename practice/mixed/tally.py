import csv

with open("campsite.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        counts = {}
        field = row["field"]
        counts[field] = counts.get(field, 0) + int(row["people"])
print(counts)
