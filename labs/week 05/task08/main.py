import numpy as np

from sensor_utils import (
    clean_sensor_rows,
    summarize_features,
    minmax_scale,
    flag_for_review
)


raw_sensor_data = np.array([
    [21.0, 42.0, 0.30],
    [24.0, 51.0, 0.55],
    [-10.0, 40.0, 0.45],
    [26.0, 68.0, 0.80],
    [32.0, 110.0, 0.95],
    [28.0, 59.0, 0.72],
    [23.0, 48.0, -0.20],
    [30.0, 74.0, 1.00]
], dtype=float)


# Clean sensor data
clean_data = clean_sensor_rows(raw_sensor_data)

print("Raw Data Shape:", raw_sensor_data.shape)
print("Clean Data Shape:", clean_data.shape)


# Summarize features
summary = summarize_features(clean_data)

print("\nFeature Summary:")
print("Mean:", summary["mean"])
print("Minimum:", summary["minimum"])
print("Maximum:", summary["maximum"])


# Scale data
scaled_data = minmax_scale(clean_data)

print("\nScaled Data:")
print(scaled_data)


# Flag readings for review
review_flags = flag_for_review(clean_data)

print("\nReview Flags:")
print(review_flags)


# Final Summary
total_readings = len(raw_sensor_data)
valid_readings = len(clean_data)
invalid_readings = total_readings - valid_readings
flagged_readings = np.sum(review_flags)

print("\n===== FINAL SUMMARY =====")
print("Total Readings:", total_readings)
print("Valid Readings:", valid_readings)
print("Invalid Readings:", invalid_readings)
print("Rows Flagged for Review:", flagged_readings)
print("Feature-wise Means:", summary["mean"])
print("Scaled Data Shape:", scaled_data.shape)
