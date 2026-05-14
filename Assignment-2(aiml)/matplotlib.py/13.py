import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("pandas.py\\titanic.csv", encoding="latin-1")

# Histogram for Age
plt.hist(df['Age'].dropna())

plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution")

plt.show()