
# import pandas as pd 

# Pandas — Module 3: Data Cleaning in Pandas

# In this module, we will learn how to clean a company's raw data. 
# This is a critical skill for a Data Analyst, because real-world datasets often contain 
# missing values, duplicate records, incorrect data types, and inconsistent information.
# 
# For example, in CodeDesk's student records, a student's fee might be missing, 
# a record might be duplicated, or fees might be stored as text. 
# We will learn how to fix all these issues using Pandas.
# 
# What Will We Learn in This Module?
# 
# What is Data Cleaning and why is it necessary?
# Identifying Missing Values — isnull() and notnull()
# Removing Missing Values — dropna()
# Filling Missing Values — fillna()
# Identifying and Removing Duplicate Records
# Checking and Changing Data Types
# Cleaning Inconsistent Text
# A Complete Practical Data-Cleaning Project
# 
# ________________________________________________________________________________________________________________________________________________
# 1. What is Data Cleaning?
# Suppose you have this raw student data:
# Name        | Course             |  Fees         |  Marks
# Amit        | Python             |  15000        |  80
# Priya       | Data Analytics     |  25000        |  90
# Rahul       | Python             |  Missing      |  75
# Neha        | Web Development    |  18000        |  Missing
# Amit        | Python             |  15000        |  80

# There are three issues in this data:
# Rahul's fees are missing.
# Neha's marks are missing.
# Amit's record appears twice.
# 
# Data Cleaning means identifying errors, missing values, duplicates, and inconsistencies in the data 
# and fixing them appropriately.
# 
# Note: Filling every missing value or removing every duplicate is not always the right approach. 
# It is important to first understand why the issue occurred in the data and what the right solution is.

# ________________________________________________________________________________________________________________________________________________
# 2. Create Your DatasetWe will use this dataset for all examples today.
import pandas as pd
import numpy as np

data = {
    "Name": ["Amit", "Priya", "Rahul", "Neha", "Amit"],
    "Course": [
        "Python",
        "Data Analytics",
        "Python",
        "Web Development",
        "Python"
    ],
    "Fees": [15000, 25000, np.nan, 18000, 15000],
    "Marks": [80, 90, 75, np.nan, 80]
}

df = pd.DataFrame(data)
print(df)


print("\n________________________________________________________________________________________")

# Here, np.nan means the value is missing. NumPy is imported for this purpose.

# ________________________________________________________________________________________________________________________________________________
# Now, let's learn how to clean this data.
# 3. Identifying Missing Values 
# — isnull() First, we need to find out where the missing values are in the data.
# 
# Example 1: Checking the entire table
print(df.isnull())


print("\n________________________________________________________________________________________")
# This will display True or False for each cell:
# True — The value is missing.
# False — The value is present.
# 
# Example 2: Counting missing values in each column
print(df.isnull().sum())


print("\n________________________________________________________________________________________")

# Expected output:
# Name      0
# Course    0
# Fees      1
# Marks     1
# dtype: int64
# This tells us that there is 1 missing value in Fees and 1 in Marks.
# 
# Example 3: Counting total missing values
print(df.isnull().sum().sum())
print("\n________________________________________________________________________________________")
# Output: 2
# A total of two values are missing.
# 
# ________________________________________________________________________________________________________________________________________________
# 
# Example 4: Viewing rows with missing values
print(df[df.isnull().any(axis=1)])
print("\n________________________________________________________________________________________")
# This shows the rows in which at least one value is missing. 
# Here, Rahul and Neha's rows will be displayed.
# Understand the Concept: 
# axis=1 means checking across each row. 
# axis=0 is used for column-wise operations.

# ________________________________________________________________________________________________________________________________________________

# 4. Identifying Present Values with notnull()
# notnull() is the opposite of isnull().
print(df.notnull())
print("\n________________________________________________________________________________________")
# True — The value is present.
# False — The value is missing.
# 
# 
# Viewing only those students whose Fees are present:
print(df[df["Fees"].notnull()])
print("\n________________________________________________________________________________________")
# This will return the rows where Fees is not missing.

# ________________________________________________________________________________________________________________________________________________

# 5. Removing Missing Values — dropna()
# Sometimes it is necessary to remove rows with missing values, 
# but before doing so, you should check how much useful data will be lost.
# 
# Example 1: Removing any row with a missing value
df_clean = df.dropna()
print(df_clean)


print("\n________________________________________________________________________________________")
# Only Amit and Priya's rows will remain, because Rahul and Neha have a missing value in at least one column.
# 
# Important: dropna() generally returns a new DataFrame. It does not automatically modify the original df.
# 
# Example 2: Removing a row only if Fees is missing
df_clean = df.dropna(subset=["Fees"])
print(df_clean)

print("\n________________________________________________________________________________________")
# This only removes rows where Fees is missing. A row can still be kept even if Marks is missing.
# 
# Example 3: Removing a row only if all values are missing
df_clean = df.dropna(how="all")
print(df_clean)

print("\n________________________________________________________________________________________")
# This removes a row where values in all columns are missing.
# Real-world tip: If the dataset is small, using dropna() without thinking can lead to losing important records. 
# First, understand the volume and cause of the missing values.
# 
# 
# ________________________________________________________________________________________________________________________________________________
# 
# 6. Filling Missing Values — fillna()
# It is not necessary to remove every missing value. 
# Often, it is better to fill it with a valid value or an appropriate replacement.
# 
# Example 1: Filling the missing value in Fees with 0
df["Fees"] = df["Fees"].fillna(0)
print(df)

print("\n________________________________________________________________________________________")
# Now Rahul's Fees will show as 0.
# Keep in mind: Filling with 0 is only right if business rules allow it. 
# If fee information is simply unavailable, filling it with 0 might give the false impression
# that the student does not have to pay any fees.
# 
# Example 2: Filling missing Marks with the average
# If we want to fill missing Marks with the average of available marks:
average_marks = df["Marks"].mean()
df["Marks"] = df["Marks"].fillna(average_marks)
print(df)

print("\n________________________________________________________________________________________")
# The available marks in our dataset are:
# Amit: 80
# Priya: 90
# Rahul: 75
# Neha: Missing
# Amit: 80
# Average:$$\frac{80+90+75+80}{4} = 81.25
# Therefore, Neha's missing marks will become 81.25.
# 
# Note: In real student records, filling marks with the average is not always appropriate. 
# This is just an example to explain the technique.
# 
# Example 3: Filling missing values in a text column
df["Course"] = df["Course"].fillna("Unknown")
print(df["Course"])

print("\n________________________________________________________________________________________")
# Now, missing values in the Course column will be filled with "Unknown".
# 
# Example 4: Filling missing values with the Median
median_marks = df["Marks"].median()
df["Marks"] = df["Marks"].fillna(median_marks)
print(df["Marks"])

print("\n________________________________________________________________________________________")
# The median is less affected by extreme values (outliers) compared to the mean.
# Difference between Mean and Median:
# mean() — Calculates the average.
# median() — Finds the middle value of sorted data.
# 
# 
# ________________________________________________________________________________________________________________________________________________
# 
# 7. Identifying Duplicate Records
# A duplicate means the exact same record exists more than once.
# In our dataset, Amit's row appears twice.
# 
# Example 1: Checking duplicate rows
print(df.duplicated())
print("\n________________________________________________________________________________________")
# Output:
# 0    False
# 1    False
# 2    False
# 3    False
# 4    True
# dtype: bool
# Here, True means that the row is a duplicate of a previous row.


# Example 2: Counting duplicate rows
print(df.duplicated().sum())

print("\n________________________________________________________________________________________")
# Output: 1


# Example 3: Viewing duplicate rows
print(df[df.duplicated()])

print("\n________________________________________________________________________________________")
# This will show Amit's duplicate row.
# 
# 
# Example 4: Removing duplicate rows
df = df.drop_duplicates()
print(df)

print("\n________________________________________________________________________________________")
# Now, only one record of Amit will remain.
# 
# 
# Example 5: Checking duplicates based only on Name
print(df.duplicated(subset=["Name"]))

print("\n________________________________________________________________________________________")
# This identifies duplicate entries based on the Name column.
# Note: Two different students can have the same name. 
# Therefore, in a real student dataset, it is often better to check for duplicate records based on 
# a unique ID like Student_ID.
# 
# Example 6: Keeping the last entry instead of the first
df = df.drop_duplicates(
    subset=["Name"],
    keep="last"
)


print("\n________________________________________________________________________________________")
# keep="first" — Keeps the first matching entry.
# keep="last" — Keeps the last matching entry.
# keep=False — Removes all duplicate occurrences.

# ________________________________________________________________________________________________________________________________________________
# 
# 8. Changing Data Types — astype()Sometimes numbers get stored as text. 
# This can cause issues when performing numerical calculations on the data.
# Example:
data = {
    "Name": ["Amit", "Priya", "Rahul"],
    "Fees": ["15000", "25000", "18000"]
}
df2 = pd.DataFrame(data)
print(df2.dtypes)

print("\n________________________________________________________________________________________")
# Here, the data type of Fees will generally be object because the values are strings.
# 
# Example 1: Converting Fees to integer
df2["Fees"] = df2["Fees"].astype(int)
print(df2.dtypes)

print("\n________________________________________________________________________________________")
# Now the data type of Fees will be integer.
# 
# Example 2: Converting Marks to float
df["Marks"] = df["Marks"].astype(float)
print(df["Marks"].dtype)

print("\n________________________________________________________________________________________")
# This will make the Marks column store floating-point values.
# 
# Example 3: Using to_numeric()
# If a column might contain some invalid text along with numbers:
df2["Fees"] = pd.to_numeric(
    df2["Fees"],
    errors="coerce"
)

print("\n________________________________________________________________________________________")
# errors="coerce" converts invalid values into NaN.
# Note: New missing values might be created after conversion. It is important to re-check them.
# 
# ________________________________________________________________________________________________________________________________________________
# 
# 9. Cleaning Text Data
# Data can have inconsistent spellings or formatting like "Python", " python ", and "PYTHON". 
# Bringing them into a standard format is very useful.
# 
# Example 1: Removing extra spaces
df["Course"] = df["Course"].str.strip()

print(df["Course"])
print("\n________________________________________________________________________________________")
# str.strip() removes leading and trailing spaces.
# 
# Example 2: Converting text to lowercase
df["Course"] = df["Course"].str.lower()

print(df["Course"])
print("\n________________________________________________________________________________________")
# For example, "Python" will change to "python".
# 
# Example 3: Converting text to title case
df["Course"] = df["Course"].str.title()

print(df["Course"])
print("\n________________________________________________________________________________________")
# For example, "data analytics" will change to "Data Analytics".
# 
# Example 4: Replacing text
df["Course"] = df["Course"].str.replace(
    "Web Development",
    "Full Stack Development",
    regex=False
)
print(df["Course"])
print("\n________________________________________________________________________________________")
# This will replace the exact text "Web Development" with "Full Stack Development".
# Note: Only perform such replacements when grouping both labels into the same category 
# aligns with business requirements.
# # 
# ________________________________________________________________________________________________________________________________________________
# 

# 16. Quick Revision

#  Function                      Purpose

# df.isnull()            -->     Identify missing values

# df.notnull()           -->     Identify present values

# df.isnull().sum()      -->     Count missing values in each column

# df.dropna()            -->     Remove rows with missing values

# df.fillna()            -->     Fill missing values

# df.duplicated()        -->     Identify duplicate records

# df.drop_duplicates()   -->     Remove duplicate records

# df.dtypes              -->     Check data types

# df.astype()            -->     Change data type

# pd.to_numeric()        -->     Convert values to numeric.

# str.strip()            -->     Remove extra spaces.

# str.lower()            -->     Convert text to lowercase.

# str.title()            -->     Convert text to title case
