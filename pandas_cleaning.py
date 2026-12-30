import pandas as pd

data = {
    "Name": ["Alex", "Priya", "John", "Alex", "Rahul"],
    "Age": [25, None, -5, 25, 30],
    "Salary": [50000, 60000, 45000, 50000, None],
    "City": ["Mumbai", "Delhi", "Pune", "Mumbai", "mumbai"]
}

df = pd.DataFrame(data)
# Remove duplicate records
df = df.drop_duplicates()

# Replace invalid ages with missing values
df.loc[df["Age"] < 0, "Age"] = None

# Fill missing ages
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing salaries
df["Salary"] = df["Salary"].fillna(df["Salary"].median())

# Standardise city names
df["City"] = df["City"].str.title()

# Reset row indices
df = df.reset_index(drop=True)

print(df)
