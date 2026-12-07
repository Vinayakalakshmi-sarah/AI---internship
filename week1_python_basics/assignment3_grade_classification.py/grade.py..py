marks = int(input("Enter your marks: "))
percentage = (marks / 100)*100
if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "Fail"
print("Percentage:", percentage, "%")
print("Grade:", grade)
