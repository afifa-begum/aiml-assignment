import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("pandas.py\\titanic.csv", encoding="latin-1")
plt.scatter(df['Age'], df['Fare'])
plt.xlabel("Age")
plt.ylabel("Fare")
plt.title("Age vs Fare")
plt.show()