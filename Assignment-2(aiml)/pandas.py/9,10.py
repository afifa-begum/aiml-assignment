import pandas as pd
df = pd.read_csv("pandas.py\\titanic.csv", encoding="latin-1")
# 9.Checking missing values in ds
print(df.isnull())
# 10. Fill missing Age with average age
df['Age'].fillna(df['Age'].mean(), inplace=True)
# Drop rows with missing Embarked
df.dropna(subset=['Embarked'], inplace=True)
print(df)