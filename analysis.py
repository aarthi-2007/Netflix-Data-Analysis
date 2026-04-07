import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("netflix.csv")

# Show data
print(df.head())

# Check missing values
print(df.isnull().sum())

# Fill missing values
df.fillna("Unknown", inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Analysis
print(df['type'].value_counts())
print(df['country'].value_counts())

# Visualization

# Movies vs TV Shows
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows")
plt.show()

# Country-wise content
sns.countplot(y='country', data=df)
plt.title("Content by Country")
plt.show()

# Release year distribution
sns.histplot(df['release_year'], bins=10)
plt.title("Release Year Distribution")
plt.show()