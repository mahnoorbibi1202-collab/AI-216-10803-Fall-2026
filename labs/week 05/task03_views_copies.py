import numpy as np

# Task 3 - Views, Copies & Accidental Mutation

# Part A - A Slice View
print("Part A - Slice View")

readings = np.array([10, 20, 30, 40, 50])

slice_view = readings[:3]

print("Original Readings:", readings)
print("Slice View:", slice_view)

# Change first value through the slice
slice_view[0] = 100

print("After Changing Slice:")
print("Slice View:", slice_view)
print("Original Readings:", readings)


# Part B - An Independent Copy
print("\nPart B - Independent Copy")

# Create a fresh array with original values
readings = np.array([10, 20, 30, 40, 50])

independent_copy = readings[:3].copy()

print("Original Readings:", readings)
print("Independent Copy:", independent_copy)

# Modify the copy
independent_copy[0] = 999

print("After Changing Copy:")
print("Independent Copy:", independent_copy)
print("Original Readings:", readings)


# Part C - Two-Dimensional Arrays
print("\nPart C - Two-Dimensional Arrays")

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Original Matrix:")
print(matrix)

# Create a two-dimensional slice view
matrix_view = matrix[:2, :2]

print("Matrix View:")
print(matrix_view)

# Modify the view
matrix_view[0, 0] = 100

print("After Changing View:")
print("Matrix View:")
print(matrix_view)

print("Original Matrix:")
print(matrix)


# Create a fresh matrix for independent copy
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# Create an independent copy of the same selection
matrix_copy = matrix[:2, :2].copy()

print("Independent Matrix Copy:")
print(matrix_copy)

# Modify the copy
matrix_copy[0, 0] = 999

print("After Changing Copy:")
print("Matrix Copy:")
print(matrix_copy)

print("Original Matrix:")
print(matrix)


# Required Explanation
print("\nRequired Explanation")

print("b = a means both variables refer to the same array.")
print("b = a[:3] creates a slice view of the original array.")
print("b = a[:3].copy() creates an independent copy.")
