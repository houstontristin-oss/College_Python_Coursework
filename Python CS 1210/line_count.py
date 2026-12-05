"""
count = 0
with open("random_floats.txt") as f:
    for n in f:
        count += 1
        
print(count)
"""
"""
import csv

prices = []

with open("price_list.csv") as fh:
    reader = csv.reader(fh)
    next(reader)
    for row in reader:
        prices.append(row[1])

average_price = sum(prices) / len(prices)
print(average_price)
"""

numbers = """1  
2
3
4
5
6
7
8
9
10""" # You can also use a list; can you use a tuple?

with open("10_lines.txt", "w") as fh:
    fh.write(numbers)

with open("10_lines.txt") as f:
    new_numbers = f.read()
    
assert numbers == new_numbers