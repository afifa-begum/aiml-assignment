import pandas as pd
import pandas as pd

df = pd.read_csv("pandas.py\\titanic.csv", encoding="latin-1")

# First 5 rows
print(df.head())

# Dataset shape
print(df.shape)

# Column names
print(df.columns)

# Dataset information
print(df.info())

print(df.describe())