"""
Tristin Houston
thousto2@uvm.edu
sphere.py

This program defines two functions, 'surface_area' and 'volume', which correspond
to each of their formula when given the Radius

When you run the script, the user is prompted to enter their desired radius.  It will
then input that value into both formula and output the surface area and volume all on
separate lines
"""
import math

def surface_area(radius):
    return 4 * math.pi * radius ** 2


def volume(radius):
    return 4/3 * math.pi * radius ** 3


def main():

    radius = int(input("What is the radius?: "))
    
    sa = surface_area(radius)
    v = volume(radius)
    
    print(f"The surface area equals: {sa:.2f}")
    print(f"The volume equals: {v:.2f}")
    
if __name__ == "__main__":
main()
    
    
    
    
    
    