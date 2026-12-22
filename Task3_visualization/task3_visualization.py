
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned datasets
levels = pd.read_csv(
    "Task1_Data_Cleaning/Cleaned_Data/cleaned_reservoir_levels.csv"
)

rainfall = pd.read_csv(
    "Task1_Data_Cleaning/Cleaned_Data/cleaned_reservoir_rainfall.csv"
)

# Convert Date
levels["Date"] = pd.to_datetime(levels["Date"])
rainfall["Date"] = pd.to_datetime(rainfall["Date"])

# Create output folder
os.makedirs("Task3_visualization", exist_ok=True)

# Reservoir Level Visualization
plt.figure(figsize=(12, 6))

for col in ["POONDI", "CHOLAVARAM", "REDHILLS", "CHEMBARAMBAKKAM"]:
    plt.plot(levels["Date"], levels[col], label=col)

plt.title("Chennai Reservoir Water Levels")
plt.xlabel("Date")
plt.ylabel("Water Level")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Task3_visualization/reservoir_levels.png")
plt.show()

# Rainfall Visualization
plt.figure(figsize=(12, 6))

for col in ["POONDI", "CHOLAVARAM", "REDHILLS", "CHEMBARAMBAKKAM"]:
    plt.plot(rainfall["Date"], rainfall[col], label=col)

plt.title("Chennai Reservoir Rainfall Analysis")
plt.xlabel("Date")
plt.ylabel("Rainfall")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Task3_visualization/rainfall.png")
plt.show()

print("VISUALIZATION COMPLETED!")
