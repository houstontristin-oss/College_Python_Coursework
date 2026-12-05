"""
Tristin Houston (thousto2@uvm.edu)
CS 1210
University of Vermont

"""
if __name__ == '__main__':
    stack = []
    string = input("Enter a string, and I'll print it backwards! ")

    for char in string:
        stack.append(char)

    print(end=' ')
    while stack:
        print(stack.pop(), end='')

    print()
