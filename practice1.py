#Write a Python program that:
#1. Accepts your name.
#2. Accepts your age.
#3. Accepts your college name.
#4. Accepts your course.
#5. Displays all the details in a meaningful sentence.

print(input("Enter your name:"))
print(int(input("Enter your age:")))
print(input("Enter your college name:"))
print(input("Enter your course:"))

name="Nithu"
age=19
college="GCU"
course="BCA"
print(f"My name is {name}")
print(f"I am {age} years old.")
print(f"I study {course} at {college}")

#Write a Python program that:
#1. Accepts two numbers from the user.
#2. Calculates their addition.
#3. Calculates their subtraction.
#4. Calculates their multiplication.
#5. Calculates their division.
#6. Displays all four results.

a=int(input("Enter the first number:"))
b=int(input("Enter the second number"))
print("Addition:",a+b)
print("Subraction:",a-b)
print("Multiplication:",a*b)
print("Division:",a/b)

#Your task:
#1. Accept the length.
#2. Accept the breadth.
#3. Calculate the area.

length=int(input("Enter the length:"))
breadth=int(input("Enter the breadth"))
area=length*breadth
print("Area:",area)

#Write a Python program to convert Celsius into Fahrenheit.

celsius=int(input("Enter temperature in celsius:"))

Fahrenheit=(celsius*9/5)+32
print("The fahrenheit value: ",Fahrenheit)


#Swap Two Variables
a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
temp=a
a=b
b=temp
print("After swapping")
print("a= ",a)
print("b=",b)
