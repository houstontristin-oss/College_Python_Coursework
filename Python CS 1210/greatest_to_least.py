"""
Pair Programming

Greatest and Least

"""

def num_to_digits(x):

    x = int(x/100)

    y = int(x % 100) / 10

    z = int(x % 10) 

    return (x, y, z)




n = int(input("What is your <1000 integer: "))

lst_1 = list(num_to_digits(number))
lst_1.sort()

if n < 0 or n > 1000:
    print("Not a valid integer")
    
print(f"Max digit: {)