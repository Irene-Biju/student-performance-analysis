
students = {
    "Ananya": 85,
    "Rahul": 72,
    "Priya": 93,
    "Arjun": 65,
    "Sneha": 89
}

# Calculate average marks
average = sum(students.values()) / len(students)

# Find the top performer
top_student = max(students, key=students.get)

print("STUDENT PERFORMANCE ANALYSIS")
print("-----------------------------")

for name, marks in students.items():
    print(name, ":", marks)

print("\nAverage Marks:", average)
print("Top Performer:", top_student)
print("Highest Marks:", students[top_student])
