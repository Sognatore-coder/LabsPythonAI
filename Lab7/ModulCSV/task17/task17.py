import csv

with open("prices.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter=';')
    for row in reader:
        if int(row["New price"]) < int(row["Old price"]):
            print(row["Name"])