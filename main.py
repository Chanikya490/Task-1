import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("population.csv")

plt.hist(data["Age"], bins=10)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()