
import pandas as pd
import os

# Load datasets
levels = pd.read_csv("Dataset/chennai_reservoir_levels.csv")
rainfall = pd.read_csv("Dataset/chennai_reservoir_rainfall.csv")

# Remove duplicate records
levels = levels.drop_duplicates()
rainfall = rainfall.drop_duplicates()

# Convert Date column
levels["Date"] = pd.to_datetime(levels["Date"], errors="coerce")
rainfall["Date"] = pd.to_datetime(rainfall["Date"], errors="coerce")

# Sort data by date
levels = levels.sort_values("Date")
rainfall = rainfall.sort_values("Date")

# Handle missing values in reservoir levels
level_cols = levels.select_dtypes(include="number").columns
levels[level_cols] = levels[level_cols].interpolate(
    method="linear", limit_direction="both"
)

# Handle missing values in rainfall using median
rain_cols = rainfall.select_dtypes(include="number").columns
for col in rain_cols:
    rainfall[col] = rainfall[col].fillna(rainfall[col].median())

# Remove rows with invalid dates
levels = levels.dropna(subset=["Date"])
rainfall = rainfall.dropna(subset=["Date"])

# Create output folder
os.makedirs("Task1_Data_Cleaning/Cleaned_Data", exist_ok=True)

# Save cleaned datasets
levels.to_csv(
    "Task1_Data_Cleaning/Cleaned_Data/cleaned_reservoir_levels.csv",
    index=False
)

rainfall.to_csv(
    "Task1_Data_Cleaning/Cleaned_Data/cleaned_reservoir_rainfall.csv",
    index=False
)

print("DATA CLEANING COMPLETED!")
print("\nReservoir Levels - Remaining Missing Values:")
print(levels.isnull().sum())

print("\nRainfall - Remaining Missing Values:")
print(rainfall.isnull().sum())

print("\nCleaned datasets saved successfully!")


