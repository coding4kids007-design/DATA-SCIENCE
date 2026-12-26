
# Refer the LP for concepts to be discussed before starting with the code

import pandas as pd

# Create a DataFrame from scratch using a dictionary
df = pd.DataFrame({
    "Name": ["Pulkit Chawla", "Tom Brouwers"],
    "Age": [23, 14],
    "City": ["Agra", "Amsterdam"]
})

# Show the number of rows in head
print(df.head())
print(df.shape)

# Accessing a column (same as accessing a dictionary)
print(df["Name"])

# Numerical operations on a column (pd.Series)
print(df["Age"].max())
print(type(df["Age"]))
print(df["Age"].shape)

# Typical summary of the data
print(df.info())

# Important calculations on numerical columns
print(df.describe())


# Loading data from a CSV file
data = pd.read_csv("titanic.csv")

print(data.head())
print(data.info())
print(data.dtypes)


# Selecting multiple columns together
nameAndAge = data[["Name", "Age"]]

print(nameAndAge.head())
print(nameAndAge.shape)


# Filtering out rows
above35 = data[data["Age"] > 35]

print(above35.head())
print(above35.shape)


# Combining multiple conditions together

class2And3 = data[data["Pclass"].isin([2, 3])]

print(class2And3[["Name", "Pclass"]].head())
print(class2And3.shape)


# Combining conditions using OR (|)
class2And3 = data[
    (data["Pclass"] == 2) | (data["Pclass"] == 3)
]

print(class2And3[["Name", "Pclass"]].head())
print(class2And3.shape)


# Combining conditions using AND (&)

maleFirstClass = data[
    (data["Sex"] == "male") & (data["Pclass"] == 1)
]

# Mean fare of male first-class passengers
print(
    "The mean fare of male first class passengers is",
    maleFirstClass["Fare"].mean()
)


# Mean fare for all Sex and Pclass combinations

femaleFirstClass = data[
    (data["Sex"] == "female") & (data["Pclass"] == 1)
]

maleSecondClass = data[
    (data["Sex"] == "male") & (data["Pclass"] == 2)
]

femaleSecondClass = data[
    (data["Sex"] == "female") & (data["Pclass"] == 2)
]

maleThirdClass = data[
    (data["Sex"] == "male") & (data["Pclass"] == 3)
]

femaleThirdClass = data[
    (data["Sex"] == "female") & (data["Pclass"] == 3)
]


print("Male First Class Mean Fare:", maleFirstClass["Fare"].mean())
print("Female First Class Mean Fare:", femaleFirstClass["Fare"].mean())
print("Male Second Class Mean Fare:", maleSecondClass["Fare"].mean())
print("Female Second Class Mean Fare:", femaleSecondClass["Fare"].mean())
print("Male Third Class Mean Fare:", maleThirdClass["Fare"].mean())
print("Female Third Class Mean Fare:", femaleThirdClass["Fare"].mean())
