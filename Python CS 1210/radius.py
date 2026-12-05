"""
Thomas Beasley and Tristan Houston
radius.py
"""
import math

def area_to_radius(area):
    radius = math.sqrt(area / math.pi)
    return radius

def radius_to_area(radius):
    area = math.pi * radius ** 2
    return area

radius_input = float(input("Give an area to convert to a radius: "))

solution = area_to_radius(radius_input)

print(f"The radius is: {solution:.2f}")
print(f"Checking Answer: {radius_to_area(solution):.2f}")