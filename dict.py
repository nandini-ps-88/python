import csv

data = [
    {"Name": "Anu", "Age": 20, "Place": "Kochi"},
    {"Name": "Arun", "Age": 21, "Place": "Kottayam"},
    
]
with open("employee.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["Name", "Age", "Place"])
    writer.writeheader()
    writer.writerows(data)
with open("employee.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

