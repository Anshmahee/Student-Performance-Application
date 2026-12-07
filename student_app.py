import csv

students = []

# Load student data from the CSV file
with open("student_data.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        students.append((
            int(row["Student_ID"]),
            row["Name"],
            int(row["Age"]),
            row["Course"],
            int(row["Mark"])
        ))

total = 0
passed = 0
failed = 0

print("STUDENT PERFORMANCE REPORT")

for sid, name, age, course, mark in students:
    grade = "A" if mark >= 80 else "B" if mark >= 70 else "C" if mark >= 60 else "D" if mark >= 50 else "F"
    status = "PASS" if mark >= 50 else "FAIL"

    total += mark
    passed += mark >= 50
    failed += mark < 50

    print(sid, name, age, course, mark, grade, status)

print("\nAverage Mark:", round(total / len(students), 2))
print("Total Students:", len(students))
print("Passed:", passed)
print("Failed:", failed)