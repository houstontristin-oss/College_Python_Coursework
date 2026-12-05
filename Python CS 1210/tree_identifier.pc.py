"""
Tristin Houston
thousto2@uvm.edu

Homework 4 Tree Identifier

"""

leaves_or_needles = input("Does it have leaves or needles? l or n: ").lower()


if leaves_or_needles == 'l':
    leaf_type = input("Are leaves simple (s) or compound (c)? ").lower()
    
    if leaf_type == 's':
        print("maple")
    elif leaf_type == 'c':
              print("ash")
    else:
        print("Invalid input for compount type. ")
        
elif leaves_or_needles == 'n':
    needle_type = input("Are needles individual (i) or clustered (c) ").lower()
    
    if needle_type == 'i':
        print("pine")
    elif needle_type == 'c':
        print("spruce")
    else:
        print("Invalid input for cluster type")
        
else:
    print("Invalid input for type of leaves")
    