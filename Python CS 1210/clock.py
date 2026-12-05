"""
Tristin Houston & Thomas Beasley
clock.py
"""

def clock(initial_time, time):
   y = (initial_time + time) % 12 
   return y

current_time = int(input("What is current hour? "))

duration = int(input("Enter the duration: "))

print(clock(current_time, duration))
    
    
    





    
    

