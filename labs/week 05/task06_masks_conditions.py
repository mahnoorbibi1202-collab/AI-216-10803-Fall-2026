import numpy as np

# Task 6: Boolean Masks, Validation & np.where()

# Given confidence scores
confidence_scores = np.array([
    0.94, 0.79, -0.10, 0.88, 1.20, 0.63, 0.81
])

# Part A — Validate

# Create Boolean mask for valid scores
validity_mask = (
    (confidence_scores >= 0.0) &
    (confidence_scores <= 1.0)
)

# Select only valid scores
valid_scores = confidence_scores[validity_mask]

# Count invalid and valid scores
invalid_count = np.sum(~validity_mask)
valid_count = len(valid_scores)

print("Part A — Validation")
print("Validity mask:", validity_mask)
print("Valid scores:", valid_scores)
print("Invalid-value count:", invalid_count)
print("Number of valid scores:", valid_count)


# Part B — Review Flags

# Mark valid scores below 0.80 as review
review_flags = np.where(
    valid_scores < 0.80,
    "review",
    "accepted"
)

print("\nPart B — Review Flags")
print("Review flags:", review_flags)


# Part C — Summary

# Mean of valid confidence scores
mean_valid_confidence = np.mean(valid_scores)

# Count accepted and review scores
accepted_count = np.sum(review_flags == "accepted")
review_count = np.sum(review_flags == "review")

# Share of valid scores marked accepted
accepted_share = accepted_count / valid_count

print("\nPart C — Summary")
print("Mean valid confidence:", mean_valid_confidence)
print("Accepted count:", accepted_count)
print("Review count:", review_count)
print("Share of valid scores marked accepted:", accepted_share)


# Required Boundary Checks

boundary_scores = np.array([
    0.0, 0.80, 1.0, -0.10, 1.20
])

boundary_mask = (
    (boundary_scores >= 0.0) &
    (boundary_scores <= 1.0)
)

print("\nBoundary Checks")
print("Boundary scores:", boundary_scores)
print("Boundary validity mask:", boundary_mask)
