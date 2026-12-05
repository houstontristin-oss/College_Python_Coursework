"""
Tristin Houston & Thomas Beasley
triangular_number.py
"""

def triangular(x):
  y = x * 0.5 * (x + 1)
  return y

n = int(input("Enter a number >= 1: "))
print(triangular(n))



