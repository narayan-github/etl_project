import pandas as pd

def extract_data():
    data = pd.read_csv("input.csv")
    print("Data extracted")
    return data
