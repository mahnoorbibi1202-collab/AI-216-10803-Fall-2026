import numpy as np

# Task 7: Feature Scaling & Numerical Model Calculations

# Part A — Min-Max Scaling

feature_matrix = np.array([
    [10.0, 100.0, 5.0],
    [20.0, 150.0, 5.0],
    [30.0, 200.0, 5.0],
    [40.0, 250.0, 5.0]
])

# Calculate column-wise minimum and maximum
column_min = np.min(feature_matrix, axis=0)
column_max = np.max(feature_matrix, axis=0)

# Calculate column spans
column_span = column_max - column_min

print("Part A — Min-Max Scaling")
print("Column minimums:", column_min)
print("Column maximums:", column_max)
print("Column spans:", column_span)

# Avoid division by zero for constant features
safe_span = np.where(column_span == 0, 1, column_span)

# Apply Min-Max Scaling
scaled_matrix = (feature_matrix - column_min) / safe_span

# Assign 0 to constant feature columns
scaled_matrix = np.where(column_span == 0, 0, scaled_matrix)

print("Scaled feature matrix:")
print(scaled_matrix)

# Check shape
print("Input shape:", feature_matrix.shape)
print("Scaled shape:", scaled_matrix.shape)
print("Same shape:", scaled_matrix.shape == feature_matrix.shape)

# Check finite values
print("All results are finite:", np.all(np.isfinite(scaled_matrix)))

print("Constant feature is assigned 0 because its minimum and maximum are equal.")


# Part B — A Simple Weighted Score

features = np.array([
    [1.0, 2.0],
    [2.0, 3.0],
    [3.0, 4.0]
])

weights = np.array([0.4, 0.6])
bias = 0.5

# Calculate one weighted score per sample
weighted_scores = features @ weights + bias

print("\nPart B — A Simple Weighted Score")
print("Weighted scores:", weighted_scores)
print("Weighted scores shape:", weighted_scores.shape)

# Explanation:
# features * weights performs element-wise multiplication.
# features @ weights performs matrix multiplication and
# calculates one weighted score for each sample.
