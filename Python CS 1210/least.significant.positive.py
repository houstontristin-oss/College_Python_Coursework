"""
Tristin Houston & Thomas Beasley
least.significant.posistive

"""



n = int(input("Enter a positive integer: "))

if n % 10:
    x = n % 10
else:
    x = 0


print(float(x))