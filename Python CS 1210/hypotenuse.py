"""
Tristin Houston
thousto2@uvm.edu

A function which, given the length of the legs of a right triangle,
calculates the length of the hypotenuse. Note that this function has two
formal parameters, and will thus requires two arguments when called.
"""

def hypotenuse(a, b):
    
    return (a ** 2 + b ** 2) ** 0.5

result_hypotenuse = hypotenuse(1, 6)
print("Hypotenuse: ", result_hypotenuse)