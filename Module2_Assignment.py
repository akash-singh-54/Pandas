# Practice Questions
import pandas as pd

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 1. Write your own code to solve the following exercises using the DataFrame above:

data = {
    "Name": ["Amit", "Priya", "Rahul", "Neha", "Vikas", "Sneha", "Raju"],
    "Course": [ "Python", "Data Analytics", "Python", "Web Development", "Data Analytics", "Python", "Cyber Security" ],
    "Fees": [15000, 25000, 15000, 18000, 25000, 15000, 35000],
    "Marks": [80, 90, 75, 85, 95, 77, 92]
}

df = pd.DataFrame(data)
print(df)

print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 2.Print only the Name column.

print(df["Name"])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 3. Select the Name and Marks columns.

print(df[["Name", "Marks"]])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 4. Extract Priya's entire row using loc[].

print(df.loc[1])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 5. Extract Rahul's Marks using loc[].

print("Rahule Marks = ",df.loc[2, "Marks"])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 6. Extract the first row using iloc[].

print(df.iloc[1])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 7. Extract the first three rows using iloc[].

print(df.iloc[0:3])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 8. Filter students whose fees are greater than ₹18,000.

print("Fees Grater than 18,000:\n\n", df[df["Fees"] >18000])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 9. Filter students whose marks are 80 or above.


print("Marks Grater than 80:\n\n", df[df["Marks"] >80])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 10. Extract only the students enrolled in the Data Analytics course.


print("Students enrolled in the Data Analytics course:\n\n", df[df["Course"] == "Data Analytics"])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 11. Extract students whose fees are equal to ₹15,000.


print("Fees fees are equal to ₹15,000:\n\n", df[df["Fees"] == 15000])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 12. Extract students with marks greater than 80 and fees greater than ₹20,000.


print("Students with Marks greater than 80 and Fees greater than ₹20,000:\n\n", df[(df["Fees"] > 20000) & (df["Marks"] >80 )])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 13. Extract students who are in the Python course or have marks greater than 90.


print("Students who are in the Python course or have Marks greater than 90:\n\n", df[(df["Course"] == "Python") | (df["Marks"] >90 )])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 14. Filter students enrolled in Data Analytics and Web Development.


print("Filter Students enrolled in Data Analytics and Web Development:\n\n", df[~((df["Course"] == "Web Development") | (df["Course"] == "Data Analytics" ))])
print("\n")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 15. Sort Marks in descending order.


print(df.sort_values("Marks", ascending = False))
print("\n")

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Sort Fees in ascending order.


print(df.sort_values("Fees"))