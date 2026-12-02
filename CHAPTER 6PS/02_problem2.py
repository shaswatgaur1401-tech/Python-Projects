'''Write a program to find out whether a student has passed or failed if it requires a total of
40% and at least 33% in each subject to pass. Assume 3 subjects and take marks as an
input from the user'''

m1 = int(input("Enter marks for subject 1: "))
m2 = int(input("Enter marks for subject 2: "))
m3 = int(input("Enter marks for subject 3: "))

# check for total percentage

total_marks = m1 + m2 + m3
total_percentage = (total_marks)*100 / 300

if (total_percentage >= 40 and m1 >= 33 and m2 >= 33 and m3 >= 33):
    print("The student has passed." , "Total percentage is:", total_percentage , "Congratulations!")
else:
    print("The student has failed." , "Total percentage is:", total_percentage , "try again next time.")
    