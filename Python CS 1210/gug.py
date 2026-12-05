# VARIABLES AND ASSIGNMENT
x = 5
name = "John"

# DATA TYPES
num_int = 10
num_float = 3.14
text = "Hello, World!"
my_list = [1, 2, 3, 4, 5]
my_tuple = (6, 7, 8, 9, 10)
my_range = range(5)

# FUNCTIONS
def add_numbers(a, b):
    return a + b

# CONDITIONALS
if x > 0:
    print("x is a positive number")
elif x == 0:
    print("x is zero")
else:
    print("x is a negative number")

# LOOPS AND ITERABLES
i = 0
while i < 5:
    print(i)
    i += 1

for item in my_list:
    print(item)

# F-STRINGS AND FORMAT SPECIFIERS
name = "Alice"
age = 30
print(f"My name is {name} and I am {age} years old.")

# CALCULATIONS
result = 3 * (4 + 5) / 2
print(result)

# BUILT-IN FUNCTIONS
my_list = [4, 1, 6, 3, 8]
print(len(my_list))
print(sum(my_list))
print(min(my_list))
print(max(my_list))

# SELECTED STRING METHODS
text = "hello"
print(text.upper())
print(text.lower())
print(text.capitalize())

# SELECTED LIST METHODS
my_list = [4, 1, 6, 3, 8]
my_list.sort()
print(my_list)
my_list.append(10)
print(my_list)
popped_item = my_list.pop()
print(popped_item)

# MEMBERSHIP TESTING AND INDEXING
if 3 in my_list:
    print("3 is in the list")
index = my_list.index(6)
print(index)

# RANGE() AND ENUMERATE()
for num in range(5):
    print(num)

for index, value in enumerate(my_list):
    print(f"Index: {index}, Value: {value}")

# MATH MODULE
import math
print(math.pi)
print(math.sqrt(25))

# RANDOM MODULE
import random
my_list = [1, 2, 3, 4, 5]
print(random.choice(my_list))
print(random.random())
print(random.randint(1, 100))

# MUTABILITY AND IMMUTABILITY
my_list[0] = 100  # Lists are mutable
# my_tuple[0] = 100  # This will raise an error because tuples are immutable
