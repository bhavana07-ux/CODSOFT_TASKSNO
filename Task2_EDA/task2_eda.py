import pandas as pd

# Load cleaned datasets
levels = pd.read_csv("Task1_Data_Cleaning/Cleaned_Data/cleaned_reservoir_levels.csv")
rainfall = pd.read_csv("Task1_Data_Cleaning/Cleaned_Data/cleaned_reservoir_rainfall.csv")

# Descriptive Statistics
print("RESERVOIR LEVEL STATISTICS")
print(levels.describe())

print("\nRAINFALL STATISTICS")
print(rainfall.describe())

# Date-wise trends
print("\nRESERVOIR LEVEL DATA")
print(levels.head())

print("\nRAINFALL DATA")
print(rainfall.head())

# Correlation
print("\nCORRELATION ANALYSIS")
print(levels.corr(numeric_only=True))

print("\nEDA COMPLETED!")