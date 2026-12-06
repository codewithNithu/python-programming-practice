#Project objective
#Create a Python program that accepts a student's marks in 5 subjects and calculates their results.

name=input("Enter the student name:")
total=0
for i in range(5):
    marks=int(input(f"Enter marks for subject {i+1}:"))
    total+=marks
    average=total/5
    if average>=90:
        grade="Grade A"
    elif average>=75:
        grade="Grade B"
    elif average>=55:
        grade="Grade C"
    else:
        grade="Better luck next time"
print("\n------Student Result------")
print("Student name:",name)
print("Total marks:",total)
print("Average marks:",average)
print("Grade:",grade)
  