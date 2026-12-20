# Name: Abhinav Sinha
# Roll Number: RU-25-10045
# Unit: 5
# Question Number: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

students = []
names = ["Aarav", "Diya", "Rohan", "Anaya", "Kabir", "Isha", "Arjun", "Meera",
         "Vivaan", "Sara", "Aditya", "Nisha", "Rahul", "Pooja", "Dev", "Tara",
         "Aman", "Riya", "Kunal", "Neha"]

for i, name in enumerate(names):
    marks = [
        55 + (i * 7) % 46,
        50 + (i * 9) % 51,
        52 + (i * 5) % 49,
        48 + (i * 11) % 53,
        60 + (i * 3) % 41
    ]
    students.append([name] + marks)

df = pd.DataFrame(students, columns=[
    "Name", "Python", "Maths", "DSA", "AI", "English"
])

subjects = ["Python", "Maths", "DSA", "AI", "English"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def get_grade(percent):
    if percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 50:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)

print("--- STUDENT DATA ---")
print(df)
print("\nSubject averages:")
print(df[subjects].mean())
print("\nGrade distribution:")
print(df["Grade"].value_counts())

# Chart 1: Bar chart of subject averages
averages = df[subjects].mean()
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, averages, label="Average marks")
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y")
plt.legend()
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             str(round(bar.get_height(), 1)), ha="center")
plt.tight_layout()
plt.savefig("subject_average.png", dpi=300)
plt.close()

# Chart 2: Pie chart of grade distribution
grade_counts = df["Grade"].value_counts()
plt.figure(figsize=(7, 5))
explode = [0.1] + [0] * (len(grade_counts) - 1)
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

# Chart 3: Histogram of percentages
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\nCharts saved:")
print("subject_average.png")
print("grade_distribution.png")
print("percentage_histogram.png")
