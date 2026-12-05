# Tristin Houston
# thousto2@uvm.edu
# Homework 06 - Cafiero
# Section E


def next_collatz(n):
    if n % 2 == 1:  
        return 3 * n + 1
    else:
        return n // 2


if __name__ == '__main__':

    while True:
        try:
            starting_number = int(input("Enter an integer greater than 1: "))
            if starting_number > 1:
                break
            else:
                print("Please enter a positive integer greater than 1.")
        except ValueError:
            print("Please enter a valid integer.")

collatz_sequence = [starting_number]

while collatz_sequence[-1] != 1:
    next_number = next_collatz(collatz_sequence[-1])
    collatz_sequence.append(next_number)



    print(collatz_sequence)

    sequence_length = len(collatz_sequence)
    print(f"The length of the sequence is {sequence_length}.")


    