# My Python Assignment - Data Visualization with Matplotlib
# Name: O'tkirbek
# Date: May 2026

import numpy as np
import matplotlib.pyplot as plt

print("=== Task 1: Mathematical Function Visualization ===")

# Creating x values from -10 to 10
x = np.linspace(-10, 10, 200)

# Different functions
y1 = x                    # linear
y2 = x**2                 # quadratic
y3 = np.sin(x)            # sine wave
y4 = np.exp(-0.1 * x) * np.cos(x)   # damped cosine

plt.figure(figsize=(10, 6))

plt.plot(x, y1, label='y = x', linestyle='-', color='blue')
plt.plot(x, y2, label='y = x^2', linestyle='--', color='red')
plt.plot(x, y3, label='y = sin(x)', linestyle=':', color='green')
plt.plot(x, y4, label='y = e^(-0.1x) * cos(x)', marker='o', markersize=3, color='purple')

plt.title("Mathematical Function Visualization")
plt.xlabel("x values")
plt.ylabel("y values")
plt.legend()
plt.grid(True)

plt.savefig("function_plot.png")
plt.show()

print("Task 1 plot saved as function_plot.png\n")


# =============================================
# Task 2 - My Own Equation
# =============================================

print("=== Task 2: My Own Equation ===")

x = np.linspace(-10, 10, 400)

# I created this mixed equation: cubic + quadratic + sin + constant
y = 0.02 * x**3 - 0.5 * x**2 + np.sin(x) + 3

plt.figure(figsize=(10, 6))
plt.plot(x, y, label='My Custom Equation', color='orange', linewidth=2)

plt.title("My Own Mathematical Equation")
plt.xlabel("x values")
plt.ylabel("y values")
plt.legend()
plt.grid(True)

plt.savefig("own_equation.png")
plt.show()

print("Task 2 plot saved as own_equation.png\n")


# =============================================
# Task 3 - Student Score Data Visualization
# =============================================

print("=== Task 3: Student Score Analysis ===")

students = ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10"]

midterm = [85, 72, 90, 66, 78, 92, 60, 74, 88, 95]
final = [80, 70, 94, 68, 75, 90, 65, 72, 84, 96]

# Calculating total score (40% midterm + 60% final)
total = 0.4 * np.array(midterm) + 0.6 * np.array(final)

# 1. Scatter Plot
plt.figure(figsize=(8, 6))
plt.scatter(midterm, final, color='blue', marker='o')
plt.title("Midterm vs Final Scores")
plt.xlabel("Midterm Scores")
plt.ylabel("Final Scores")
plt.grid(True)
plt.savefig("score_scatter.png")
plt.show()

# 2. Histogram of Total Scores
plt.figure(figsize=(8, 6))
plt.hist(total, bins=5, color='skyblue', edgecolor='black')
plt.title("Distribution of Total Scores")
plt.xlabel("Total Scores")
plt.ylabel("Frequency")
plt.grid(True)
plt.savefig("score_histogram.png")
plt.show()

# 3. Bar Chart
plt.figure(figsize=(8, 6))
plt.bar(students, total, color='green')
plt.title("Student Total Scores")
plt.xlabel("Students")
plt.ylabel("Total Scores")
plt.grid(True, axis='y')
plt.savefig("score_bar_chart.png")
plt.show()

print("Task 3 plots completed!\n")


# =============================================
# Task 4 - Best-Fit Line and Prediction
# =============================================

print("=== Task 4: Best-Fit Line & Prediction ===")

# Finding the best fit line using polyfit
slope, intercept = np.polyfit(midterm, final, 1)

# Creating the prediction line
prediction_line = slope * np.array(midterm) + intercept

plt.figure(figsize=(8, 6))
plt.scatter(midterm, final, label='Original Data', color='blue')
plt.plot(midterm, prediction_line, label='Best-Fit Line', color='red', linewidth=2)

plt.title("Score Prediction (Best Fit Line)")
plt.xlabel("Midterm Scores")
plt.ylabel("Final Scores")
plt.legend()
plt.grid(True)

plt.savefig("score_prediction.png")
plt.show()

print("Prediction Examples:")
pred1 = slope * 50 + intercept
pred2 = slope * 75 + intercept
pred3 = slope * 100 + intercept

print(f"Predicted final for midterm 50  → {pred1:.1f}")
print(f"Predicted final for midterm 75  → {pred2:.1f}")
print(f"Predicted final for midterm 100 → {pred3:.1f}")

print("\nAll tasks completed successfully!")
