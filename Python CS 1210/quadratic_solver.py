"""
Tristin Houston
thousto2@uvm.edu

Homework 4 Quadradic Solver

"""

import math


# Starting with the defined function
def calc_discriminant(a, b, c):
    
    return b ** 2 - 4 * a * c


if __name__ == '__main__':
    # Prompt the user for coefficients
    a = float(input("Enter value for a: "))
    b = float(input("Enter value for b: "))
    c = float(input("Enter value for c: "))
    
    # Calculate the discriminant
    discriminant = calc_discriminant(a, b, c)
    
    # Check the value of the discriminant
    if discriminant < 0:
        print("There are no real roots to this equation.")
    elif discriminant == 0:
        # Calculate the single real root
        root = -b / (2 * a)
        print(f"There is one real root to this equation: {root:.3f}")
    else:
        # Calculate both real roots
        root1 = (-b + math.sqrt(discriminant)) / (2 * a)
        root2 = (-b - math.sqrt(discriminant)) / (2 * a)
        # Print both real root(s)
        print(f"The two roots of the equation are {root1:.3f} and {root2:.3f}")
