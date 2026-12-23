import csv
import requests
import json

data = [
    ["ID", "Name", "Python", "Java", "Maths"],
    [1, "Shakeer", 85, 90, 88],
    [2, "Bharath", 70, 75, 80],
    [3, "Harsha", 55, 65, 60]
]

with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(data)

users = requests.get("https://jsonplaceholder.typicode.com/users").json()

result = []

with open("students.csv") as f:
    for r in list(csv.DictReader(f)):
        total = int(r["Python"]) + int(r["Java"]) + int(r["Maths"])
        grade = "A" if total >= 250 else "B" if total >= 200 else "C" if total >= 150 else "D"

        result.append({
            "Name": r["Name"],
            "Total": total,
            "Grade": grade,
            "Email": users[int(r["ID"])-1]["email"]
        })

with open("result.json", "w") as f:
    json.dump(result, f, indent=4)

print(result)


