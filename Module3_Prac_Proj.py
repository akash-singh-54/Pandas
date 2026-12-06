# Complete Practical Project — Student Data Cleaning

# Now we will clean a new raw dataset.
# In this dataset:Name has extra spaces.
# Fees has a missing value.
# Marks has a missing value.
# There is a duplicate record.
# Fees is stored as text.
# 
print("______________________________________________________________________________")
# Step 1: Creating Raw Data
import pandas as pd
import numpy as np

data = {
    "Student_ID": [101, 102, 103, 104, 101],
    "Name": [" Amit ", "Priya", "Rahul", "Neha", " Amit "],
    "Course": [
        "Python",
        "Data Analytics",
        "Python",
        "Web Development",
        "Python"
    ],
    "Fees": ["15000", "25000", None, "18000", "15000"],
    "Marks": [80, 90, 75, np.nan, 80]
}

df = pd.DataFrame(data)
print(df)


print("\n________________________________________________________________________________________")
# Step 2: Inspecting Data Information
df.info()
print("\n________________________________________________________________________________________")
print(df.isnull().sum())
print("\n________________________________________________________________________________________")
print(df.duplicated().sum())

# Note: df.info() displays the output on its own, 
# so calling df.info() directly is sufficient.
# 
print("\n________________________________________________________________________________________")
# Step 3: Removing Extra Spaces from Names
df["Name"] = df["Name"].str.strip()

print("\n________________________________________________________________________________________")
# Step 4: Making Fees Numeric
df["Fees"] = pd.to_numeric(
    df["Fees"],
    errors="coerce"
)

print("\n________________________________________________________________________________________")
# Step 5: Checking Missing Values
print(df.isnull().sum())

print("\n________________________________________________________________________________________")
# Step 6: Removing Duplicate Records
# In this dataset, Student_ID identifies a unique student. 
# If a duplicate ID genuinely represents a duplicate record:
df = df.drop_duplicates(
    subset=["Student_ID"],
    keep="first"
)
# Here, keep="first" is chosen because the duplicate entry in this example 
# is simply a repeated record of the same student. 
# In a real dataset, if there are conflicting records, 
# first verify which record is accurate.
# 
print("\n________________________________________________________________________________________")
# Step 7: Handling Missing Fees
# If the actual fee amount is unavailable, do not assume it is 0 without confirmation. 
# For now, you can view the row with missing Fees separately:
missing_fees = df[df["Fees"].isnull()]
print(missing_fees)
# If business rules state that excluding such rows from analysis is appropriate:
df = df.dropna(subset=["Fees"])

print("\n________________________________________________________________________________________")
# Step 8: Handling Missing Marks
# If removing rows with missing marks is considered appropriate for this exercise:
df = df.dropna(subset=["Marks"])

print("\n________________________________________________________________________________________")
# Step 9: Final Data Check
print(df)
print("\n________________________________________________________________________________________")
df.info()
print("\n________________________________________________________________________________________")
print(df.isnull().sum())
print("\n________________________________________________________________________________________")
print(df.duplicated().sum())
print("\n________________________________________________________________________________________")
# With this, you can verify whether any missing values or duplicates remain 
# after the selected cleaning steps.
# Note: In this project, rows with missing Fees and Marks were removed, 
# so the final dataset will have fewer records. 
# In real-world work, you should evaluate data loss and its impact on your analysis 
# before doing this.