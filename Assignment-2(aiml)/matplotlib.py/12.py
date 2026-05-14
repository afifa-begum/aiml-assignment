import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("pandas.py\\titanic.csv", encoding="latin-1")

# Count male and female passengers
counts = df['Sex'].value_counts()

# Pie chart
plt.pie(counts.values, labels=counts.index, autopct='%1.1f%%')

plt.title("Male vs Female Passengers")

plt.show()