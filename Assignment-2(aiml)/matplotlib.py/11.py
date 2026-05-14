import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("pandas.py\\titanic.csv", encoding="latin-1")

# Count passengers by class
counts = df['Pclass'].value_counts().sort_index()

# Bar chart
plt.bar(counts.index, counts.values)

plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")
plt.title("Passenger Count by Class")

plt.show()