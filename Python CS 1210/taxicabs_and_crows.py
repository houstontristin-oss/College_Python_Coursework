"""
Tristin Houston
thousto2@uvm.edu
taxicabs_and_crows.py

This program defines two functions, 'taxicab_distance' and 'crow_distance',
to find both of their distances.

When you run this script, it will prompt you to enter the number of street blocks and avenue blocks.
It will then calculate both distances, and then display the results.
"""
import math

STREET_BLOCKS_PER_MILE = 20
AVENUE_BLOCKS_PER_MILE = 7

def taxicab_distance(streets, avenues):
    return streets/STREET_BLOCKS_PER_MILE + avenues/AVENUE_BLOCKS_PER_MILE 


def crow_distance(streets, avenues):
     return math.sqrt((streets ** 2 + avenues ** 2))
    
    
def main():
    
    streets = int(input("How many street blocks must you travel? "))
    avenues = int(input("How many avenue blocks must you travel? "))
    
    taxicab = taxicab_distance(streets, avenues)
    crow = crow_distance(streets, avenues)
    
    difference = abs(taxicab - crow)
    
    print(f"The crows flight is {difference:.2f} miles shorter")
    
if __name__ == "__main__":
        main()

    
    
    