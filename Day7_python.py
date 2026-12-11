#Create and display a set of five numbers.

numbers={10,20,25,60,90}
print(numbers)

#Remove duplicate elements from a set.

num={10,20,10,5,5,5}
print(num)

#Add and remove elements using add() and remove().

my_set={"Apple","Mango","Kiwi"}
my_set.add("Banana")
my_set.remove("Apple")
print(my_set)

#Find the union and intersection of two sets.

A={101,102,103,104,105}
B={104,105,106,107,108}
print(A|B)
print(A&B)
print(A^B)
print(A-B)

#Find the number of unique elements using len().

numbers={201,202,109,890,780}
print("Total unique elements:",len(numbers))
