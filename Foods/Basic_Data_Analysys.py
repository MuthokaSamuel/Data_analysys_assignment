

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

try:
    df = pd.read_csv("local_foods.csv")
    print("Dataset loaded successfully!\n")
except FileNotFoundError:
    print("File not found!!")
    exit()


#exploring the dataset

Print("first 5 rows of the dataset:")
print(df.head(), "\n")

print("Dataset Info:")
print(df.head(), "\n")

print("missing values per column:")
print (df.isnull().sum(), "\n")

#Data analysis
print("Basic Statistics")
print(df.describe(), "\n")
grouped =df.groupby("Category").mean(numeric_only=True)
print(grouped, "\n")
print("Observation: Animal products are highest in protein and fat While cereals are highest in Carbohydrates")

#Visualization
plt.style.use("seaborn-v0_8")
#line chart
plt.figure(figsize=(8,5))
plt.plot(df['Food'], df['Calories'], marker="0", label="Calories")
plt.title("Line Chart of Calories per Food")
plt.xlabel("Food Item")
plt.ylabel("Calories")
plt.xticks(rotation=45)
plt.legend()
plt.show()

#Bar
plt.figure(figsize(8,5))
sns.barpplot(x="Category", y="Protein", data=df, estimator="mean", palette="Set2")
plt.title("Bar Chart of Average Protein per Food")
plt.xlabel("Food Category")
plt.ylabel("Average Protein in grams")
plt.show()

#histogram
plt.figure(figsize=(8,5))
plt.hist(df['carbohydrates'], bins=10, color="orange", edgecolor="black")
plt.title("Histogram of Distribution Carbohydrates")
plt.xlabel("Carbohydrates")
plt.ylabel("Frequency")
plt.show()

#scatterplot
plt.figure(figsize(8,5))
sns.scatterplot(x="Calories", y="Protein", hue="Category", data=df, palette= "Dark2", s=100)
plt.title("ScatterPlot of Calories vs Proteins")
plt.xlabel("Calories")
Plt.ylabel("Protein")
plt.legend(title="Category")
plt.show()