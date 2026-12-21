import csv, json


names = ["Arun", "Priya", "Rahul", "Divya", "Karthik"]
with open("names.txt", "w") as f:
    for n in names:
        f.write(n + "\n")

with open("names.txt") as f:
    for i, line in enumerate(f, 1):
        print(f"{i}. {line.strip()}")


students = [
    {"name": "Arun", "marks": 55},
    {"name": "Priya", "marks": 48},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 88},
    {"name": "Karthik", "marks": 60},
]

with open("students.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["name", "marks"])
    w.writeheader()
    w.writerows(students)

with open("students.csv") as f:
    for row in csv.DictReader(f):
        if int(row["marks"]) > 60:
            print(f"Above 60: {row['name']} {row['marks']}", end=" | ")
print()


with open("students.json", "w") as f:
    json.dump(students, f, indent=2)

with open("students.json") as f:
    data = json.load(f)
    print(data)


try:
    with open("missing.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("missing.txt -> File not found")