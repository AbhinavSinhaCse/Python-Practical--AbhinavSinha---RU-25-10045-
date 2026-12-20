# Name: Abhinav Sinha
# Roll Number: RU-25-10045
# Unit: 1
# Question Number: 1.3
# Immutable Student Gradebook Analytics

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = []
    for j in range(4):
        marks.append(float(input("Enter marks in subject " + str(j + 1) + ": ")))
    students.append((roll, name, tuple(marks)))

print("\n--- STUDENT RESULTS ---")
results = []
subject_totals = [0, 0, 0, 0]
passed_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(mark >= 40 for mark in marks):
        passed_all += 1

    for j in range(4):
        subject_totals[j] += marks[j]

    results.append((name, percentage))
    print(roll, name, "Total:", total, "Percentage:", round(percentage, 2), "Grade:", grade)

if students:
    topper = max(students, key=lambda s: sum(s[2]))
    lowest = min(students, key=lambda s: sum(s[2]))
    print("\nTopper:", topper[1], "Total:", sum(topper[2]))
    print("Lowest scorer:", lowest[1], "Total:", sum(lowest[2]))
    print("Subject averages:", [round(x / n, 2) for x in subject_totals])
    print("Students passing all subjects:", passed_all)
    ranked = tuple(name for name, percent in sorted(results, key=lambda x: x[1], reverse=True))
    print("Ranked student names:", ranked)
else:
    print("No student records entered.")
