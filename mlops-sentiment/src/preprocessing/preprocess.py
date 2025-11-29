# src/preprocessing/preprocess.py
import pandas as pd
from sklearn.model_selection import train_test_split

def load_dataset(path="data/imdb_sample.csv"):
    df = pd.read_csv(path)
    return df

def prepare_data(df, test_size=0.2, random_state=42):
    X = df["text"].astype(str).tolist()
    y = df["label"].astype(int).tolist()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    return X_train, X_test, y_train, y_test

if __name__ == "__main__":
    df = load_dataset()
    X_train, X_test, y_train, y_test = prepare_data(df)
    print("Train size:", len(X_train), "Test size:", len(X_test))
