"""
Starter code for diabetes classification using a decision tree classifier.
CS 2510 Introduction to Artificial Intelligence
Clayton Cafiero <cbcafier@uvm.edu>

Tristin Houston - thousto2@uvm.edu - houstontristin@gmail.com
"""
from collections import defaultdict
import pickle

import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt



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

    # Split into training set and temp set
    X_train, X_temp, Y_train, Y_temp = train_test_split(
        X, Y, shuffle=True, test_size=0.3, random_state=42
    )

    # Split temp set into validation and test sets. Since temp is 30% of
    # dataset, this will give us 15% each for validation and test sets.
    X_val, X_test, Y_val, Y_test = train_test_split(
        X_temp, Y_temp, shuffle=True, test_size=0.5, random_state=42
    )

    scores = defaultdict(list)

    for depth in range(1, 21):
        for seed in range(10):
            clf_dtc = DecisionTreeClassifier(
                max_features=4,
                max_depth=depth,
                random_state=seed,
            )
            clf_dtc.fit(X_train, Y_train)
            score = clf_dtc.score(X_test, Y_test)
            scores[depth].append(score)

    depths = list(range(1, 21))
    mean_scores = [np.mean(scores[d]) for d in depths]

    print('Decision tree mean accuracies by max_depth:')
    for depth, mean_score in zip(depths, mean_scores):
        print(f'max_depth={depth:2d}  mean_accuracy={mean_score:.4f}')

    best_depth = depths[int(np.argmax(mean_scores))]
    best_score = max(mean_scores)
    print(f'\nBest mean test accuracy: {best_score:.4f} at max_depth={best_depth}')

    plt.figure(figsize=(10, 6))
    plt.plot(depths, mean_scores, marker='o')
    plt.title('Decision Tree Accuracy vs. Maximum Depth')
    plt.xlabel('Maximum Depth')
    plt.ylabel('Mean Accuracy (10 Trees)')
    plt.xticks(depths)
    plt.ylim(0.85, 1.01)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('dtree_accuracy_plot.png', dpi=200)
    plt.show()

