"""
Tristin Houston
thousto2@uvm.edu
Section A or C or smth Cafiero

"""

import math

def prime_test(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

if __name__ == '__main__':
    n = int(input("Enter an integer > 1: "))
    while n < 2:
        n = int(input("Enter an integer > 1: "))

    if prime_test(n):
        print(f"{n} is prime.")
    else:
        print(f"{n} is not prime.")


        
