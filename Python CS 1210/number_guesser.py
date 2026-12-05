"""
Tristin Houston
thousto2@uvm.edu
Section Idk Cafiero
Number Guessa!
Getchya numbas 'ere!
"""

import random        # Don't change this line!
import sys           # Don't change this line!

MAX_GUESSES = 10     # Don't change this line!
UPPER_BOUND = 1024   # Don't change this line!


def guess(target, guesses):
    while True:
        try:
            user_input = int(input("Enter your guess: "))
            if user_input < 1 or user_input > 1024:
                print("INVALID! Guesses must be in the range [1, 1024]. Try again.")
            elif user_input in guesses:
                print(f"INVALID! You have already guessed {user_input}. Try again.")
            else:
                guesses.append(user_input)
                if user_input == target:
                    return True
                elif user_input < target:
                    print("LOW!")
                else:
                    print("HIGH!")
                return False
        except ValueError:
            print("INVALID! Guess must be a valid integer. Try again.")


def play(target):
    print(f"Try to guess a number between 1 and {UPPER_BOUND}.")
    guesses = []
    for i in range(MAX_GUESSES, 0, -1):
        print(f"You have {i} guesses remaining")
        if guess(target, guesses):
            print(f"WIN! The secret number was {target} and it took you {MAX_GUESSES - i + 1} guesses.")
            return
    print(f"LOSE! The secret number was {target}.")
    

if __name__ == '__main__':
    if len(sys.argv) > 1:                # Don't change this line!
        random.seed(sys.argv[1])         # Don't change this line!
    target = random.randint(1, UPPER_BOUND)   # Use random.randint() here.
    play(target)                  # Don't change this line!
    # No more lines are needed here!


