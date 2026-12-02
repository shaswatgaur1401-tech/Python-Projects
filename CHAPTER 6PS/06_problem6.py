''' Write a program to calculate the grade of a student from his marks from the following
    scheme:
    90 to 100 - Ex
    80 to 89 - A
    70 to 79 - B
    60 to 69 - C
    50 to 59 - D
    <50 - F '''

marks = int(input("Enter the marks of the student: "))

if (marks >= 90 and marks <= 100):
    grade = "Ex"
elif (marks >= 80 and marks < 90):
    grade = "A"
elif (marks >= 70 and marks < 80):
    grade = "B"
elif (marks >= 60 and marks < 70):
    grade = "C"
elif (marks >= 50 and marks < 60):
    grade = "D"
else:
    grade = "F"

print("The grade of the student is:", grade)     # you can also use 'f-string' to format the output message with the grade calculated.
