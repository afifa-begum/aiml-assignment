import pandas as pd

df = pd.read_csv("pandas.py\\titanic.csv", encoding="latin-1")

# Total number of passengers
print("Total passengers:", len(df))

# Total male and female passengers
print("Male passengers:", (df['Sex'] == 'male').sum())
print("Female passengers:", (df['Sex'] == 'female').sum())

# Average age
print("Average age:", df['Age'].mean())

# Maximum fare
print("Maximum fare:", df['Fare'].max())

# Minimum fare
print("Minimum fare:", df['Fare'].min())

#decription of the dataset
print(df.describe())