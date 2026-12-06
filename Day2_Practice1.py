#Check whether a number is positive, negative or zero.

number=20
if number>0:
  print("The number is positive")
elif number<0:
    print("The number is negative")
else:
   print("The number is zero")


#Check whether a number is even or odd.

number=18
if number%2==0:
    print("The number is even")
else:
    print("The number is odd")


#Find the largest of two numbers.
a=int(input("Enter the first number"))
b=int(input("Enter the second number"))
if a>b:
    print("A is largest number")
elif a==b:
    print("Both are equal")
else:
    print("B is largest")


#Calculate grades based on marks.

marks=92
if marks>=90:
   print("Grade A")
elif marks>=75:
    print("Grade B")
elif marks>=55:
    print("Grade C")
else:
    print("Better up next time")


#Write a Python program to check whether a given year is a leap year or not.

year=2026
if year%400==0:
    print("It is a leap year")
elif year%100==0:
    print("It is not a leap year")
elif year%4==0:
    print("It is a leap year")
else:
    print("Not a leap year")
    
     