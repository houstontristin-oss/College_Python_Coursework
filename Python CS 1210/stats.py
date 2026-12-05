# Tristin Houston
# thousto2@uvm.edu
# Homework 06 - Cafiero
# Section E


import math


def mean(numbers):
   
    return sum(numbers) / len(numbers)


def std_dev(numbers):
   
    m = mean(numbers)
    
    squared_diff_sum = sum((x - m) ** 2 for x in numbers)
    
    variance = squared_diff_sum / len(numbers)
    
    return math.sqrt(variance)


if __name__ == '__main__':

    numbers_list = []

for i in range(5):
    number = float(input("Enter a real number: "))
    numbers_list.append(number)

    
    mean_result = mean(numbers_list)
    std_dev_result = std_dev(numbers_list)

    print(f"The mean is {mean_result:.3f} and the standard deviation is {std_dev_result:.3f}.")


