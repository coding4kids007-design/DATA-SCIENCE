
# Hello World of Machine Learning
# Iris Data Machine Learning Project

# The main purpose of this project is to get the kid accustomed
# with the steps of a machine learning project discussed
# in the previous lesson.

# The child must be able to relate the sequence of steps
# in order and understand the need for them.


# Import the Required Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Splitting the data into training and testing
from sklearn.model_selection import train_test_split

# Algorithm that we will be using
from sklearn.tree import DecisionTreeClassifier

# For finding accuracy
from sklearn import metrics


# Get the data into the program
data = pd.read_csv('data.csv')


# Verify that the data has been successfully imported
print(data.head())
print(data.info())


# Data preprocessing
# setosa = 0, versicolor = 1, virginica = 2

data["species"] = data["species"].replace({
    "setosa": 0,
    "versicolor": 1,
    "virginica": 2
})


# Basic data-analysis step
# Could be left in the interest of time since
# we are not dropping any columns over here


# Graph of petal height vs species,
# petal width vs species,
# sepal length vs species,
# sepal width vs species

plt.subplot(221)
plt.scatter(
    data["petal_length"],
    data["species"],
    s=10,
    c='green',
    marker='o'
)

plt.subplot(222)
plt.scatter(
    data["petal_width"],
    data["species"],
    s=10,
    c='red',
    marker='o'
)

plt.subplot(223)
plt.scatter(
    data["sepal_length"],
    data["species"],
    s=10,
    c='blue',
    marker='o'
)

plt.subplot(224)
plt.scatter(
    data["sepal_width"],
    data["species"],
    s=10,
    c='orange',
    marker='o'
)

plt.show()


# Separating independent and dependent variables

Y = data["species"]

X = data.drop("species", axis=1)

# print(X.head())


# Splitting the dataset into training and testing sets

X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.2,
    random_state=1
)

print(X_train.shape)
print(X_test.shape)


# Creating the Decision Tree model

model = DecisionTreeClassifier(
    max_depth=3,
    random_state=1
)


# Training the model

model.fit(X_train, Y_train)


# Making predictions

predictions = model.predict(X_test)


# Finding the accuracy

print(
    "Accuracy:",
    metrics.accuracy_score(Y_test, predictions)
)
