# Read a CSV and save a summary as JSON
import csv
import json

with open("students.csv", encoding="utf-8") as file:
    students = list(csv.DictReader(file))

total = 0
for student in students:
    total += int(student["grade"])
average = total / len(students)
print(f"Average: {average:.1f}")

passed = [s["name"] for s in students if int(s["grade"]) >= 80]
summary = {"average": round(average, 1), "passed": passed}

with open("summary.json", "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=4)
print("Summary saved.")

with open("summary.json", encoding="utf-8") as file:
    copy = json.load(file)
print(copy["passed"])
