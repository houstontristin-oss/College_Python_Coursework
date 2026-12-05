"""

Lab 5 Thomas & Tristin

"""
"""

e = enumerate([1, 2, 3])
for t in e:
    print(t)
    
for t in enumerate(['a', 'b', 'c']):
    print(f"The element at index {t[0]} is {t[1]}")
    
for i, e in enumerate(['a', 'b', 'c']):  #This is unpacking the tuple on the fly
    print(f"The element at index {i} is {e}")
"""

"""

def my_max(n):
    m = n[0]
    for n in lst:
        if (n > m):
            m = n;
    return m


def my_min(n):
    m = n[0]
    for n in lst:
        if (n <= m):
            m = n;
    return m

"""

"""

else ValueError
    print("Invalid input")


lst = [2, 4, 6, 8, 20, 12, 14, 1]
print(my_max(lst))
print(my_min(lst))

"""


def count_ooo(seq):
    if not seq:
        return 0
    
    count = 0
    max_value = seq[0]
    
    for i in range(1, len(seq)):
        if seq[i] < max_value:
            count += 1
        else:
            max_value = seq[i]
            
        return count