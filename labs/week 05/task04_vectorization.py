import numpy as np

# Task 4 - Vectorization & Numerical Data Types


# Part A - Convert Temperatures Without a Python Loop

temperatures_c = [0.0, 10.0, 22.5, 30.0, 40.0]

# Version 1: Python list using a normal loop
fahrenheit_list = []

for c in temperatures_c:
    f = (c * 9 / 5) + 32
    fahrenheit_list.append(f)

print("Python List Fahrenheit:")
print(fahrenheit_list)


# Version 2: NumPy vectorized expression
temperatures_array = np.array(temperatures_c)

fahrenheit_array = (temperatures_array * 9 / 5) + 32

print("NumPy Fahrenheit:")
print(fahrenheit_array)


# Verify both versions produce equivalent results
print("Results are Equivalent:")
print(np.allclose(fahrenheit_list, fahrenheit_array))


# Part B - Element-Wise Operations

base_scores = np.array([0.70, 0.82, 0.91, 0.77])

score_adjustments = np.array([0.03, -0.02, 0.01, 0.05])

# Calculate adjusted scores without a loop
adjusted_scores = base_scores + score_adjustments

print("\nAdjusted Scores:")
print(adjusted_scores)

# Minimum, maximum and average
print("Minimum Score:", adjusted_scores.min())
print("Maximum Score:", adjusted_scores.max())
print("Average Score:", adjusted_scores.mean())


# Part C - dtype Matters

pixels = np.array([0, 64, 128, 255], dtype=np.uint8)

# Print original dtype
print("\nOriginal Pixels:")
print(pixels)

print("Original dtype:")
print(pixels.dtype)

# Convert array to floating-point type
pixels_float = pixels.astype(float)

print("Float Pixels:")
print(pixels_float)

print("Float dtype:")
print(pixels_float.dtype)

# Scale values into the range [0, 1]
scaled_pixels = pixels_float / 255

print("Scaled Pixels:")
print(scaled_pixels)

print("Scaled dtype:")
print(scaled_pixels.dtype)
