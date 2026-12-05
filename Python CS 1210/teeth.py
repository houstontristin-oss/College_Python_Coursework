"""
A program with a function
"""

NUM_TEETH = 32

def has_all_teeth(n):
    return n == NUM_TEETH


print(__name__)

if __name__ == '__main__':
    
        teeth = int(input("How many? "))
        print(has_all_teeth(teeth))