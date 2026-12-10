#Write a function that accepts a person's name and displays a greeting message.

def greet(name="Student"):
    print("Hello",name)
greet()
greet("Sneha")

#Write a function that accepts two numbers and returns their sum

def add(a,b):
    return a+b
result=add(10,20)
print("Sum:",result)

#Write a function to check whether a given number is even or odd.

def number(n):
    if n %2 ==0:
        print("The number is even")
    else:
        print("The number is odd")

number(14)
number(7)

#Write a function that accepts three numbers and finds the largest.

def largest(a, b, c):
    if a >= b and a >= c:
        print("A is largest number")
    elif b >= a and b >= c:
        print("B is largest number")
    else:
        print("C is largest number")

largest(10, 15, 20)
largest(20, 19, 25)
largest(67, 98, 34)
