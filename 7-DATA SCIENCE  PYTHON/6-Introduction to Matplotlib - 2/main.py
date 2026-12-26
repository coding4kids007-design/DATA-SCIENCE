
# Target - To explain the different types of plots
# possible using Matplotlib

import matplotlib.pyplot as plt
import numpy as np


# 1. HISTOGRAM
# Explain the case of using a histogram - Frequency chart

ages = [22, 55, 36, 45, 21, 67, 45, 23, 89, 11,
        33, 67, 88, 67, 89, 12, 6, 9, 48, 68, 18]

bins = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

plt.hist(ages, bins, histtype='bar', rwidth=0.8)

plt.xlabel("Age Interval")
plt.ylabel("Frequency")
plt.title("Histogram")
plt.show()


# 2. SCATTER PLOT
# Explain what a scatter plot is and its use cases

x = [1, 2, 3, 4, 5, 6, 7, 8, 9]
y = [0, 1, 0, 1, 0, 1, 0, 1, 0]

plt.scatter(x, y, label="Scatter Plot",
            color='red', marker='o', s=50)

plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Scatter Plot")
plt.legend()
plt.show()


# 3. PIE CHART
# Explain what a pie chart is and its use cases

slices = [6, 1, 12, 1, 3]

activities = [
    "sleeping",
    "eating",
    "working",
    "netflix",
    "workout & friends"
]

cols = ['c', 'm', 'r', 'b', 'g']

plt.pie(slices, labels=activities,
        colors=cols, startangle=90, shadow=True)

plt.title("Day Chart")
plt.show()


# 4. STACK PLOT
# Explain stack plot and its use cases

days = [1, 2, 3, 4, 5]

eating = [2, 3, 4, 3, 2]
sleeping = [7, 8, 6, 11, 7]
working = [7, 8, 7, 2, 2]
playing = [8, 5, 7, 8, 13]

plt.plot([], [], color='m', label="Eating", linewidth=5)
plt.plot([], [], color='c', label="Sleeping", linewidth=5)
plt.plot([], [], color='r', label="Working", linewidth=5)
plt.plot([], [], color='k', label="Playing", linewidth=5)

plt.stackplot(days, eating, sleeping, working, playing,
              colors=['m', 'c', 'r', 'k'])

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Stack Plot")
plt.legend()
plt.show()


# 5. SUBPLOTS
# To make use of a single Matplotlib window
# to draw multiple plots

# plt.figure() - The Matplotlib window
# plt.subplot(221)
# 2 - Total rows
# 2 - Total columns
# 1 - Index in the subplot matrix

def f(t):
    return np.exp(-t) * np.cos(2 * np.pi * t)


t1 = np.arange(0, 5, 0.1)
t2 = np.arange(0, 5, 0.02)

plt.figure()

plt.subplot(221)
plt.plot(t1, f(t1), 'bo')

plt.subplot(224)
plt.plot(t2, np.cos(2 * np.pi * t2))

plt.show()
