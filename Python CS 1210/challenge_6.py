"""
Lab 8
"""

count = 1
with open("challenge_6.py") as f:
    for line, code in enumerate(f, 1):
        print(line, code, end="")
        count += 1
        z = 1
        m = 0
        m = "henlo"