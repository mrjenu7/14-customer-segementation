import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("customers.csv")

print("Dataset Preview:")
print(df.head())

# Basic statistics
print("\nStatistics:")
print(df.describe())

# Scatter plot
plt.scatter(df["annual_income"], df["spending_score"])

plt.title("Customer Segmentation")
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")

plt.show()