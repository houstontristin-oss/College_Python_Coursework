"""
Starter code for diabetes classification using random forest classifier.
CS 2510 Introduction to Artificial Intelligence
Clayton Cafiero <cbcafier@uvm.edu>

Tristin Houston - thousto2@uvm.edu - houstontristin@gmail.com
"""

import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split


if __name__ == '__main__':

    # Load from pickle
    try:
        with open('features.pkl', 'rb') as f:
            X = pickle.load(f)
        with open('target.pkl', 'rb') as f:
            Y = pickle.load(f)
    except FileNotFoundError:
        print('File not found. Please run `fetch.py` and verify pickles have been saved.')
        raise SystemExit(1)

    # Split into training set and temp set
    X_train, X_temp, Y_train, Y_temp = train_test_split(
        X, Y, shuffle=True, test_size=0.3, random_state=42
    )

    # Split temp set into validation and test sets. Since temp is 30% of
    # dataset, this will give us 15% each for validation and test sets.
    X_val, X_test, Y_val, Y_test = train_test_split(
        X_temp, Y_temp, shuffle=True, test_size=0.5, random_state=42
    )

    n_estimators = 100
    clf_rf = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=4,
        max_features=4,
        random_state=42,
    )

    # Fit the model to the training data
    clf_rf.fit(X_train, Y_train)

    # Make predictions on the test set
    y_pred_rf = clf_rf.predict(X_test)

    # Evaluate accuracy
    accuracy = accuracy_score(Y_test, y_pred_rf)
    print(f'Random forest accuracy (n_estimators={n_estimators}): {accuracy:.4f}')

    # Detailed classification report for further insight
    print('\nClassification report:')
    print(classification_report(Y_test, y_pred_rf, target_names=['benign', 'malignant']))
