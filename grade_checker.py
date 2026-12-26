number = float(input("Enter a Marks : "))

if number > 100 or number < 0:
   grade = "Invalid score. Enter a number from 0 to 100"
elif number >= 90:
    grade = "A"
elif number >=80:
    grade = "B"
elif number >=70:
    grade= "C"
elif number >60:
    grade= "D"
else:
    grade= "F"

print("Grade is",  grade)