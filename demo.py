std_name: str = input("Enter your name: ")
roll_no: int = int(input("Enter Roll No.: "))

total_obtained: int = 0
total_marks: int = 300
grade: str = ''
result: str = ''

for i in range(1, 4):
    total_obtained += int(input(f"Enter marks of {i} subject: "))

percentage = total_obtained / total_marks * 100

if percentage < 50:
    grade = 'Fail'
    result = 'Failed'

elif percentage >= 80:
    grade = 'A+'
    result = 'Pass'

elif percentage >= 70:
    grade = 'A'
    result = 'Pass'

elif percentage >= 60:
    grade = 'B'
    result = 'Pass'

else:
    grade = 'C'
    result = 'Pass'

print(f"\nName of Student: {std_name}")
print(f"Roll No: {roll_no}")
print(f"Total Marks: {total_obtained}")
print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {grade}")
print(f"Result: {result}")