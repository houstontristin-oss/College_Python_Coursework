"""
Tristin Houston (thousto2@uvm.edu)
CS 1210
University of Vermont
For this and all assignments, the use of round() or format() or old-style
formatting with % is prohibited.
All formatting for printing to console should be done with f-strings.
"""

import csv
import math

def mean(lst):
    """Calculate the mean of the argument supplied for lst."""
    return sum(lst) / len(lst)

def std_dev(lst):
    """Calculate the standard deviation of the argument supplied for lst."""
    mean_val = mean(lst)
    variance = sum((x - mean_val) ** 2 for x in lst) / len(lst)
    return math.sqrt(variance)


if __name__ == '__main__':
    with open('co2_ppm.csv', mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header
        co2_data = [float(row[1]) for row in reader]

    mean_value = mean(co2_data)
    std_dev_value = std_dev(co2_data)
    most_recent_observation = co2_data[-1]

    with open('results.txt', mode='w') as results_file:
        results_file.write(f"Mean: {mean_value:.2f}\n")
        results_file.write(f"Standard deviation: {std_dev_value:.2f}\n")
        results_file.write(f"Most recent observation: {most_recent_observation:.2f}\n")