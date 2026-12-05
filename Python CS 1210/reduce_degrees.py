"""
Tristin Houston
thousto2@uvm.edu

A function which reduces any arbitrary number of degrees to the interval 
[0,360).

"""

def deg_reduce(degrees):
    degrees %= 360
    if degrees < 0:
        degrees +=360 # Adds 360 to negative degrees
    return degrees

result_deg_reduce = deg_reduce(550)
print("Reduced degrees: ", result_deg_reduce)