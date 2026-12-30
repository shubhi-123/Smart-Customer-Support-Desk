
import pandas as pd

DATA_PATH = "backend/data/raw/customer_support.csv"

df = pd.read_csv(DATA_PATH)

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nFIRST FIVE ROWS:")
print(df.head())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nCATEGORY DISTRIBUTION:")
print(df["category"].value_counts())

print("\nINTENT DISTRIBUTION:")
print(df["intent"].value_counts())

print("\nDUPLICATES:")
print(df.duplicated().sum())
