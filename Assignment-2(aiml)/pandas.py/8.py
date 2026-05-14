import pandas as pd

df = pd.read_csv("pandas.py\\titanic.csv", encoding="latin-1")

# Passengers older than 30
print(df[df['Age'] > 30])

# Female passengers
print(df[df['Sex'] == 'female'])

# Passengers who survived
print(df[df['Survived'] == 1])

# First-class passengers
print(df[df['Pclass'] == 1])