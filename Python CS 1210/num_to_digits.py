"""
Pair Programming

Num to Digits

"""

def num_to_digits(x):

    x = int(x/100)

    y = int(x % 100) / 10

    z = int(x % 10) 

    return (x, y, z)




n = int(input("What is your <1000 integer: "))

if n < 0 or n > 1000:
    print("Not a valid integer")
    
print(num_to_digits(n))