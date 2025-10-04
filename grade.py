marks1 = float(input("Enter student's marks for subject 1: "))
marks2 = float(input("Enter student's marks for subject 2: "))
marks3 = float(input("Enter student's marks for subject 3: "))
marks4 = float(input("Enter student's marks for subject 4: "))
marks5 = float(input("Enter student's marks for subject 5: "))
sum= marks1 + marks2 + marks3 + marks4 + marks5
marks = sum / 5
print("Average Marks:", marks)

if marks >= 90:
    grade = 'A'
elif marks >= 80:
    grade = 'B'
elif marks >= 70:
    grade = 'C'
elif marks >= 60:
    grade = 'D'
else:
    grade = 'Fail'

print("Grade:", grade)
print("End of program")