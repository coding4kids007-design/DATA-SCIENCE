
import pandas as pd

# Loading the Titanic dataset
data = pd.read_csv("titanic.csv")


# Get a particular column based on a condition
adult_names = data.loc[data["Age"] > 18, "Name"]
print(adult_names)


# Slicing - Same as NumPy 2D slicing
# First index is for rows and second is for columns
# Follows the same syntax as the range function
print(data.iloc[9:25, 2:5])


# Changing values in the dataset
# Specify the rows and the particular column to change
data.iloc[0:3, 3] = "Pulkit Chawla"
print(data["Name"])


# Save the data locally to verify changes
data.to_csv("changedData.csv")


# Creating new columns in the DataFrame
data["Test"] = data["Fare"] + 2

data["Test2"] = data["Fare"] * data["Pclass"]
# Any mathematical operation could be considered


# Renaming column names
data_renamed = data.rename(
    columns={
        "Pclass": "Passenger Class",
        "Sibsp": "Sibling"
    }
)

print(data_renamed.info())


# Performing mathematical operations on multiple columns
print(data["Age"].mean())

print(data[["Age", "Fare"]].mean())


# Aggregation operations
print(data.agg({
    "Age": ["min", "max", "median"],
    "Fare": ["min", "max", "median"]
}))


# Grouping data categorically

print(data[["Sex", "Age"]].groupby("Sex").mean())

print(data.groupby("Sex")["Age"].mean())


# Mean ticket price for each Sex and Passenger Class combination
print(data.groupby(["Sex", "Pclass"])["Fare"].mean())


# Get the count of rows in each category
print(data["Pclass"].value_counts())

print(data.groupby("Pclass")["Pclass"].count())


# Sorting the data
data.sort_values(by="Age")

print(data[["Name", "Age"]].head())

data.sort_values(by=["Pclass", "Age"], ascending=False)


# Operations on Text Data

# Convert names to lowercase
data["NameLowercase"] = data["Name"].str.lower()

# Split names using comma
data["Name"].str.split(",")

# Extract surname from Name
data["Surname"] = data["Name"].str.split(",").str.get(0)

# Replace male and female with M and F
data["Sex_short"] = data["Sex"].replace({
    "male": "M",
    "female": "F"
})
