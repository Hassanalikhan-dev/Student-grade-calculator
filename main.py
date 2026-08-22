name = input("Enter Student Name: ")
math = int(input("Enter Math Marks: "))
english = int(input("Enter English Marks: "))
computer = int(input("Enter Computer Science Marks: "))
chemistry = int(input("Enter Chemistry Marks: "))
physics = int(input("Enter Physics Marks: "))

total = math + english + computer + chemistry + physics

percentage = (total/500) * 100

print(f"\nStudent: {name}")
print(f"Total: {total}/500")
print(f"Percentage: {percentage:.2f}%")

if percentage >= 80:
    grade = "A"
    
elif percentage >= 70:
    grade = "B"

elif percentage >= 60:
    grade = "C"
    
elif percentage >= 50:
    grade = "D"
    
else:
    grade = "F"
    
print(f"Grade: {grade}")

if percentage >= 50:
    status = "Pass"
else:
    status = "Fail"

print(f"Status: {status}")
    