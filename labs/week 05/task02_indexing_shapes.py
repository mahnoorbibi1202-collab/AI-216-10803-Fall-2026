import numpy as np

# Given sensor data
sensor_features = np.array([
    [20.0, 45.0, 0.30],
    [24.0, 52.0, 0.55],
    [27.0, 61.0, 0.70],
    [30.0, 72.0, 0.85]
])

# Part A - Inspect the Matrix
print("Shape:", sensor_features.shape)
print("Dimensions:", sensor_features.ndim)
print("Size:", sensor_features.size)
print("Data Type:", sensor_features.dtype)

# Part B - Indexing and Slicing
print("First Observation:", sensor_features[0])
print("Final Vibration Score:", sensor_features[-1, 2])

temperatures = sensor_features[:, 0]
print("Temperatures:", temperatures)

humidity_column = sensor_features[:, 1:2]
print("Humidity Column:", humidity_column)

print("First Three Observations:")
print(sensor_features[:3])

print("Last Two Feature Columns:")
print(sensor_features[:, 1:])

# Part C - Reshaping
values = np.arange(1, 13)
reshaped_values = values.reshape(4, 3)

print("Reshaped Matrix:")
print(reshaped_values)

single_feature = np.array([10, 20, 30, 40])
reshaped_feature = single_feature.reshape(4, 1)

print("Reshaped Single Feature:")
print(reshaped_feature)

# Shape Checks
print("Temperature Shape:", temperatures.shape)
print("Humidity Shape:", humidity_column.shape)
