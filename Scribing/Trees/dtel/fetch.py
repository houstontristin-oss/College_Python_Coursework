"""
Utility program to fetch and preprocess data from University of California at
Irvine machine learning repo: Wisconsin Breast Cancer Diagnostic

https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic

CS 2510 Introduction to Artificial Intelligence
Clayton Cafiero <cbcafier@uvm.edu>
"""
import pickle

from sklearn.preprocessing import LabelEncoder
from ucimlrepo import fetch_ucirepo


if __name__ == '__main__':

    print("Fetching data from University of California at Irvine's")
    print("machine learning dataset repository (UCI MLR).")
    print("This may take a minute or two...")
    id = 17   # wisconsin breast cancer
    raw_data = fetch_ucirepo(id=id)

    # Features and targets are pandas dataframes.
    X = raw_data.data.features
    Y = raw_data.data.targets
    # print(Y)

    # Here we do a little light preprocessing. Wisconsin breast cancer
    # dataset uses B = benign, M = malignant in Diagnosis field (Y target).
    # Here we convert to 0 and 1, respectively.
    Y = Y.apply(LabelEncoder().fit_transform)
    # Here we convert Y to a series from a single-column dataframe
    Y = Y.squeeze()

    # Save as pickle
    with open('features.pkl', 'wb') as f:
        pickle.dump(X, f)
    with open('target.pkl', 'wb') as f:
        pickle.dump(Y, f)

    print("Done! Data are now stored in pickles!")
    print("Here's a little more information about the dataset. ")
    for k, v in raw_data.metadata.items():
        if not isinstance(v, dict):
            print(f"{k}: {v}")

    print()
    print(raw_data.variables)
