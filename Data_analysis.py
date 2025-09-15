import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for beautiful plots — because beauty honors the community!
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Load a sample CSV dataset
try:
    df = sns.load_dataset('tips')
except FileNotFoundError:
    print("Error: Dataset not found. Please ensure the dataset is available.")
    # Exit or handle the error as appropriate for your application
except Exception as e:
    print(f"An error occurred while loading the dataset: {e}")
    # Exit or handle the error as appropriate for your application


# print the first few rows and the info to confirm loading
print(df.head())
print(df.info())

# 1. print the first 5 rows of the DataFrame df
print("First 5 rows of the DataFrame:")
print(df.head())

# 2. Print the concise summary of the DataFrame df
print("\nDataFrame Information:")
df.info()

# 3. Calculate and print the number of missing values for each column
print("\nMissing values per column:")
print(df.isnull().sum())

# Check for missing values
print("Missing values per column:")
print(df.isnull().sum())

# Handle missing data (This dataset has no missing values, but for a real dataset, you would add code here)
# Example: df.fillna(df.mean(), inplace=True) or df.dropna(inplace=True)

# Handle incorrect data types (This dataset has correct data types, but for a real dataset, you would add code here)
# Example: df['column_name'] = pd.to_numeric(df['column_name'], errors='coerce')


# 1. Calculate and print descriptive statistics for numerical columns
print("Descriptive Statistics for Numerical Columns:")
print(df.describe())

# 2. Group by 'day' and calculate mean of 'total_bill' and 'tip'
print("\nMean Total Bill and Tip by Day:")
print(df.groupby('day', observed=False)[['total_bill', 'tip']].mean())

# 3. Group by 'sex' and calculate mean of 'total_bill' and 'tip'
print("\nMean Total Bill and Tip by Sex:")
print(df.groupby('sex', observed=False)[['total_bill', 'tip']].mean())

# 4. Group by 'smoker' and calculate mean of 'total_bill' and 'tip'
print("\nMean Total Bill and Tip by Smoker Status:")
print(df.groupby('smoker', observed=False)[['total_bill', 'tip']].mean())

# 1. Create a histogram of the 'total_bill' column
plt.figure(figsize=(10, 6))
sns.histplot(df['total_bill'], kde=True)
plt.title('Distribution of Total Bill')
plt.xlabel('Total Bill')
plt.ylabel('Frequency')
plt.show()

# 2. Create a bar chart showing the average 'tip' amount for each 'day'
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='day', y='tip', errorbar=None, estimator=np.mean, palette='viridis')
plt.title('Average Tip Amount by Day')
plt.xlabel('Day of the Week')
plt.ylabel('Average Tip')
plt.show()

# 3. Create a scatter plot showing the relationship between 'total_bill' and 'tip'
plt.figure(figsize=(12, 7))
sns.scatterplot(data=df, x='total_bill', y='tip', size='size', hue='time', sizes=(50, 500), alpha=0.6, palette='deep')
plt.title('Total Bill vs. Tip by Table Size and Time')
plt.xlabel('Total Bill')
plt.ylabel('Tip')
plt.legend(title='Time', loc='upper left')
plt.show()

# 4. Create a box plot of 'total_bill' by 'time'
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x='time', y='total_bill', palette='pastel')
plt.title('Distribution of Total Bill by Time of Day')
plt.xlabel('Time of Day')
plt.ylabel('Total Bill')
plt.show()

# Interpretations of the plots:

# 1. Histogram of Total Bill
print("Interpretation of the Histogram of Total Bill:")
print("This histogram shows the distribution of the total bill amounts. The distribution appears right-skewed, meaning there are more instances of smaller total bills and fewer instances of larger total bills. The majority of the total bills fall between $10 and $20, with a peak around $15.")
print("-" * 30)

# 2. Bar Chart of Average Tip Amount by Day
print("Interpretation of the Bar Chart of Average Tip Amount by Day:")
print("This bar chart compares the average tip amount across different days of the week. It shows that the average tip amounts are relatively similar across Thursday, Friday, Saturday, and Sunday, with Saturday having a slightly higher average tip and Friday having a slightly lower average tip.")
print("-" * 30)

# 3. Scatter Plot of Total Bill vs. Tip by Table Size and Time
print("Interpretation of the Scatter Plot of Total Bill vs. Tip:")
print("This scatter plot visualizes the relationship between the total bill and the tip amount. There appears to be a positive correlation between the total bill and the tip, meaning as the total bill increases, the tip amount also tends to increase. The plot also incorporates table size (represented by point size) and time of day (represented by color), showing how these factors might influence the total bill and tip.")
print("-" * 30)

# 4. Box Plot of Total Bill by Time of Day
print("Interpretation of the Box Plot of Total Bill by Time of Day:")
print("This box plot compares the distribution of total bills for 'Lunch' and 'Dinner'. It shows that the median total bill for dinner is higher than for lunch. The spread of total bills (indicated by the interquartile range) is also larger for dinner. There are also some outliers, particularly for dinner, indicating some significantly high total bills during that time.")