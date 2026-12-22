import csv
from datetime import datetime

def get_value(pair):
    return(pair)[1]

## -- DICT --
total = {}
days = {}
with open("sales.csv") as f:
    for row in csv.DictReader(f):                      ## once per row
        money = int(row["qty"]) * int(row["price"])    ## this row's money
        item = row["item"]
        total[item] = total.get(item, 0) + money                       ## one pot for everything
        d = datetime.strptime(row["date"], "%Y-%m-%d")
        day = d.strftime("%A")
        days[day] = days.get(day, 0) + money
ranked = sorted(total.items(), key=get_value, reverse=True)                                          ## once, after the loop
for pair in ranked[:3]:
    print(pair)
print(days)

with open("summary.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["item", "money"])
    for pair in ranked[:3]:
        writer.writerow(pair)

