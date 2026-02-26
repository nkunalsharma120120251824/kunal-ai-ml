#Student Grade Calculator
name = input("Enter student's name: ")

marks1 = float(input("Enter marks for subject 1: "))
marks2 = float(input("Enter marks for subject 2: "))
marks3 = float(input("Enter marks for subject 3: "))
total_marks = marks1 + marks2 + marks3
percentage = (total_marks / 300) * 100
if percentage >= 75:
    grade = 'A'
elif percentage >= 60:
    grade = 'B'
elif percentage >= 40:
    grade = 'C'
else:
    grade = 'F'
print("\n---Result---")
print("Name: ", name)
print("Total Marks: ", total_marks, "/300")
print("Percentage: ", percentage, "%")
print("Grade: ", grade)
