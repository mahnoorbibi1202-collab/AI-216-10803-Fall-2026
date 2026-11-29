import numpy as np


def clean_sensor_rows(readings):
    valid = (
        (readings[:, 0] >= 0) & (readings[:, 0] <= 50) &
        (readings[:, 1] >= 0) & (readings[:, 1] <= 100) &
        (readings[:, 2] >= 0) & (readings[:, 2] <= 1)
    )

    return readings[valid]


def summarize_features(readings):
    if len(readings) == 0:
        raise ValueError("No rows to summarize")

    return {
        "mean": np.mean(readings, axis=0),
        "minimum": np.min(readings, axis=0),
        "maximum": np.max(readings, axis=0)
    }


def minmax_scale(readings):
    if len(readings) == 0:
        raise ValueError("No rows to scale")

    minimum = np.min(readings, axis=0)
    maximum = np.max(readings, axis=0)

    difference = maximum - minimum
    difference[difference == 0] = 1

    scaled = (readings - minimum) / difference

    return scaled


def flag_for_review(readings):
    flags = (
        (readings[:, 0] > 27) |
        (readings[:, 2] >= 0.70)
    )

    return flags
