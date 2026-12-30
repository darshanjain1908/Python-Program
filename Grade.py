print("===== STUDENT GRADE CALCULATOR =====")

name = input("Enter student name: ")

marks1 = float(input("Enter marks in Maths: "))
marks2 = float(input("Enter marks in Physics: "))
marks3 = float(input("Enter marks in Chemistry: "))
marks4 = float(input("Enter marks in C Programming: "))
marks5 = float(input("Enter marks in English: "))

total = marks1 + marks2 + marks3 + marks4 + marks5
percentage = total / 5

print("\n----- RESULT -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

if percentage >= 90:
    print("Grade: A+")
elif percentage >= 80:
    print("Grade: A")
elif percentage >= 70:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")