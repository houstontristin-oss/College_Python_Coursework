"""

least_significant.py
"""


n = float(input("Enter a positive integer: "))

if n % 100 and n > 0:
    x = n % 100
elif n % -100:
    x = n % -100
else:
    x = 0
    
print(float(x))
