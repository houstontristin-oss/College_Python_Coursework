"""
Utility program to load and inspect data once it's been stored in pickles.

CS 2510 Introduction to Artificial Intelligence
Clayton Cafiero <cbcafier@uvm.edu>
"""
import pickle

import pandas as pd


if __name__ == '__main__':

    # Load from pickle
    try:
        with open('features.pkl', 'rb') as f:
            X = pickle.load(f)
        with open('target.pkl', 'rb') as f:
            Y = pickle.load(f)
    except FileNotFoundError:
        print('File not found. Please run `fetch.py` and verify pickles have been saved.')
        exit(1)

    print()

    n = 10
    print()
    print(f"Displaying first {n} feature (X) records:")
    print(X.head(n))
    print()

    class_counts = Y.value_counts()
    positives = class_counts.iloc[1]
    negatives = class_counts.iloc[0]
    # positives = class_counts.get(1, 0)  # this approach is deprecated!
    # negatives = class_counts.get(0, 0)  # this approach is deprecated!
    total = positives + negatives
    print("Targets:")
    print(f"Positives: {positives:,} ({positives / total:.1%})")
    print(f"Negatives: {negatives:,} ({negatives / total:.1%})")
    print(f"Total: {total:,} ({1:.1%})")
    print()

    # Concatenate X and Y into a single dataframe for easy correlation calculation
    data = pd.concat([X, Y], axis=1)

    # Calculate correlations of all features with Y (target) and sort by absolute value
    correlations = data.corr()['Diagnosis'].drop('Diagnosis')   # Target name in Wisconsin breast cancer data
    correlations_sorted = correlations.abs().sort_values(ascending=False)

    # Display top correlated features with Y
    print("Most strongly correlated features:")
    print(correlations_sorted.head(10))
