import numpy as np

# Task 5 - Broadcasting, Aggregations & axis

features = np.array([
    [10.0, 100.0, 1.0],
    [20.0, 200.0, 2.0],
    [30.0, 300.0, 3.0],
    [40.0, 400.0, 4.0]
])


# Part A - Aggregation

print("Part A - Aggregation")

# 1. Mean of all values as one scalar
overall_mean = features.mean()

print("Overall Mean:", overall_mean)
print("Overall Mean Shape:", np.shape(overall_mean))


# 2. Mean of each feature column using axis=0
column_means = features.mean(axis=0)

print("Column Means:", column_means)
print("Column Means Shape:", column_means.shape)


# 3. Mean of each sample row using axis=1
row_means = features.mean(axis=1)

print("Row Means:", row_means)
print("Row Means Shape:", row_means.shape)


# 4. Minimum and maximum of each feature column
column_minimum = features.min(axis=0)
column_maximum = features.max(axis=0)

print("Column Minimum:", column_minimum)
print("Column Minimum Shape:", column_minimum.shape)

print("Column Maximum:", column_maximum)
print("Column Maximum Shape:", column_maximum.shape)


# Part B - Broadcasting

print("\nPart B - Broadcasting")

# Subtract per-column means from original matrix
centered_features = features - column_means

print("Centered Features:")
print(centered_features)

# Verify same shape
print("Original Shape:", features.shape)
print("Centered Shape:", centered_features.shape)

# Verify each column mean is approximately zero
print("Centered Column Means:")
print(centered_features.mean(axis=0))

# Multiply every column by a different factor
factors = np.array([1.0, 0.1, 10.0])

scaled_features = centered_features * factors

print("Factors:", factors)
print("Scaled Features:")
print(scaled_features)

print("Scaled Features Shape:", scaled_features.shape)


# Part C - Reason About an Incompatible Shape

print("\nPart C - Incompatible Shape")

row_offsets = np.array([1.0, 0.5, 1.5, 2.0])

print("Row Offsets:", row_offsets)
print("Row Offsets Shape:", row_offsets.shape)

# Direct addition is incompatible
# features + row_offsets

# Reshape row_offsets into a column
reshaped_offsets = row_offsets.reshape(4, 1)

print("Reshaped Offsets:")
print(reshaped_offsets)

print("Reshaped Offsets Shape:", reshaped_offsets.shape)

# Add reshaped offsets to features
result = features + reshaped_offsets

print("Result:")
print(result)

print("Result Shape:", result.shape)
