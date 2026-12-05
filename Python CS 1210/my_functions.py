"""
Tristin Houston
thousto2@uvm.edu
Homework 2 Functions List
"""

def sqrt(x):
    
    return x ** 0.5


def hypotenuse(a, b):
    
    return (a ** 2 + b ** 2) ** 0.5


def deg_reduce(degrees):
    degrees %= 360
    if degrees < 0:
        degrees +=360 # Adds 360 to negative degrees
    return degrees