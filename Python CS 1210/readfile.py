"""
Tristin Houston (thousto2@uvm.edu)
CS 1210
University of Vermont
"""

while True:
    filename = input("Enter a filename (or 'q' to quit): ")

    if filename.lower() == 'q':
        break

    try:
        with open(filename) as file:
            contents = file.read()
            print(contents)
    except FileNotFoundError:
        print("File not found. Please enter a valid filename or 'q' to quit.")