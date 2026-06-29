# To Print
print("Hello World!")

# Declaration of Variables
a = 10          # Integer
b = 20.5        # Float
c = "Python"    # String
d = True       # Boolean
e = ""         # Empty String
# Print Variables
print("Integer:", a)
print("Float:", b)
print("String:", c)
print("Boolean:", d)
print("Empty String:", e)

str = "New Text"
print("New String:", str)

x, y, z = 12, 19.93, "Date"
print("", x, y, z)

#Concat 2 different data types
num = 5
text = " apples"
print("{} {}".format(num, text))

#Define List and Print
my_list = [1, 2.5, "Hello", False]
print("List:", my_list) 
#Print by Index
print("First Element:", my_list[0])
print("Third Element:", my_list[2])
print("", my_list[-1])
#Print List Length
print("List Length:", len(my_list))
#Print List Slicing
print("Sliced List (1 to 3):", my_list[0:3])
#Insert Element at Index 2
my_list.insert(2, "Inserted")
print("List after Insertion:", my_list)
#Append Element at End
my_list.append("Appended")
print("List after Appending:", my_list)
#Remove Element
my_list.remove(2.5)
print("List after Removal:", my_list)
#Update Element at Index 1
my_list[1] = "Updated"
print("List after Update:", my_list)
#Delete Element at Index 0
del my_list[0]
print("List after Deletion:", my_list)
#Loop through List
print("Looping through List:")
for item in my_list:
    print(item)

#Define Tuple and Print
my_tuple = (10, 20.5, "World", True)
print("Tuple:", my_tuple)
#Print by Index
print("Second Element:", my_tuple[1])
#Print Tuple Length
print("Tuple Length:", len(my_tuple))
#Print Tuple Slicing
print("Sliced Tuple (0 to 2):", my_tuple[0:2])
#Loop through Tuple
print("Looping through Tuple:")
for item in my_tuple:
    print(item)

#Define dictionary and Print
my_dict = {"name": "Alice", "age": 30, "city": "New York"}
print("Dictionary:", my_dict)
#Print Value by Key
print("Name:", my_dict["name"])
print("Age:", my_dict["age"])
#Print Dictionary Length
print("Dictionary Length:", len(my_dict))
#Insert Key-Value Pair
my_dict["profession"] = "Engineer"
print("Dictionary after Insertion:", my_dict)
#Update Value by Key
my_dict["age"] = 31
print("Dictionary after Update:", my_dict)
#Remove Key-Value Pair
del my_dict["city"]
print("Dictionary after Removal:", my_dict)
#Loop through Dictionary
print("Looping through Dictionary:")
for key, value in my_dict.items():
    print(f"{key}: {value}")

#if blocks
num = 15
if num > 10:
    print(f"{num} is greater than 10")
elif num == 10:
    print(f"{num} is equal to 10")
else:
    print(f"{num} is less than 10")

#Nested if
if num > 5:
    if num < 20:
        print(f"{num} is between 5 and 20")

#Looping with for
print("For Loop from 0 to 4:")
for i in range(5):
    print(i)

#Summation using for loop
total = 0
for i in range(1, 6):
    total = total + i #total += is
print(total)

#Printing numbers and jumping one number
for i in range(0, 10, 2):   #0+2
    print(i)

#Looping with while
print("While Loop from 0 to 4:")
count = 0
while count < 5:
    print(count)
    count += 1
    #break condition stops the execution of loop abruptly
    #continue condition is used when we want to skip the current iteration

#Function Definition and Call
def call(name):
    print("My name is: "+name)

def greet(name):
    return f"Hello, {name}!"
print(greet("Alice"))
print("Multiples of 2")
#Function call
greet() # type: ignore

#