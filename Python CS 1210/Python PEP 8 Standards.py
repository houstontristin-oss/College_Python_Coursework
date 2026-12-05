"""
Python Standards - PEP8
Tristin Houston

"""

import math  	# Imports if any


BARS_PER_MINUTE = 4 	# Constants if any

def minute(bars):
    return bars // BARS_PER_MINUTE
          
          
    # Leave two paragraphs empty under each function

if __name__ == "__main__":
    
    bars = int(input("How many bars? "))
    print(f"You can make {minute(bars)} complete lyrical bars.")
    
   