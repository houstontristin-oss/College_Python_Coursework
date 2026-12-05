import random


"""

choices = ['rock', 'paper', 'scissors']

computers_choice = random.choice(choices)
my_choice = random.choice(choices)
    
print(f"{computers_choice} vs. {my_choice}")



deck = ['h', 'o', 'l', 'a', 'y', 'M', 'O', 'L', 'A', 'Y', '1', '2', '3']

random.shuffle(deck)

print(deck)


x = random.random()
random.seed(x)
new = random.choice("HOLYCOW")
print("")

"""

"""
Exercise 1 -

for i in range(1, 10):

    print(random.choice(['Heads', 'Tails']))

"""
"""
Exercise 2 - 


heads = 0
tails = 0

for i in range(10):
    result = random.random()
    if result < 0.5:
        tails += 1
    else:
        heads += 1
        
print(f"{heads} : {tails}")
        
"""
"""
Exercise 3 -

heads = 0
tails = 0

for i in range(10):
    result = random.random()
    if result < 0.516:
        tails += 1
    else:
        heads += 1
        
print(f"{heads} : {tails}")
""""""
Exercise 4

deck = ['A', 'K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2', '1']


random.shuffle(deck)

while deck:
    print(deck.pop())
"""
"""
Exercise 5 - 

money = int(input("Enter any amount of money: "))

count = 0 
max_winnings = money

while money:
    result = random.choice(["H", "T"])
    if result == "H":
        money += 1
    else:
        money -= 1
    count += 1
    if money > max_winnings:
        max_winnings = money
    
        
print(count)
print(f"At one point you had {max_winnings}")

"""

die = ['1','2','3','4','5','6']

for i in range(2):
    die1 = random.choice(die)
    die2 = random.choice(die)
     
    print(f"You rolled {die1} "
          f"+  + {die2} "
          f" = {die1 + die2}")


