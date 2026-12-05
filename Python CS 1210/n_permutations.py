"""
Tristin Houston & Thomas Beasley
n_permutations.py
"""
import math

def n_permutations(n,r):
    y = math.factorial(n) / math.factorial(n-r)
    return y

elements = int(input("Enter a value for n, the number of elements in the set: "))
chosen = int(input("Enter the number of elements chosen, r: "))

print(f"There are {int(n_permutations(elements,chosen)):,} given n = {elements} and r = {chosen}")