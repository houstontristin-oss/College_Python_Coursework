"""
Geometric Mean"""

import statistics

def calculate_geometric_mean(values):
    if not all(x > 0 for x in values):
        raise ValueError("All values must be positive.")

    product = 1
    for value in values:
        product *= value

    return product ** (1 / len(values))


values = [4, 16, 32, 64, 128]
print("Custom function result:", calculate_geometric_mean(values))
print("Statistics module result:", statistics.geometric_mean(values))