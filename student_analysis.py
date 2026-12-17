
students = {}

n = int(input("How many students? "))

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks

average = sum(students.values()) / len(students)

top_student = max(students, key=students.get)

print("\nSTUDENT PERFORMANCE REPORT")
print("---------------------------")

for name, marks in students.items():
    print(name, ":", marks)

print("\nAverage Marks:", average)
print("Top Performer:", top_student)
print("Highest Marks:", students[top_student])
