"""

Next Recaman
Tristin Houston
thousto2@uvm.edu

"""

def next_recaman(seq):
    if len(seq) == 0:
        return 0
    
    current_term = seq[-1]
    backward = current_term - len(seq)
    if backward > 0 and backward not in seq:
        return backward
    else:
        return current_term + len(seq)

# Examples
print(next_recaman([]))  # Output: 0
print(next_recaman([0, 1, 3]))  # Output: 6
print(next_recaman([0, 1, 3, 6, 2, 7, 13, 20]))  # Output: 12