def load_data(df):
    df.to_csv("output.csv", index=False)
    print("Data loaded to output.csv")
