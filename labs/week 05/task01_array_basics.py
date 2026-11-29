import numpy as np

scores_list = [65, 75, 85, 95]

scores_array = np.array(scores_list)

print("Original List:", scores_list)

print("Original Array:", scores_array)

#PART A:
print("List + List:", scores_list + scores_list)

print("Array + Array:", scores_array + scores_array)

updated_scores = scores_array + 5

print("Scores after adding 5:", updated_scores)

#PART B:

print("\nPart B — Array Information")

print("Array Values:", scores_array)

print("Python Type:", type(scores_array))

print("Shape:", scores_array.shape)

print("Ndim:", scores_array.ndim)

print("Size:", scores_array.size)

print("Dtype:", scores_array.dtype)

#PART C:
print("\nPart C — Creating Arrays")

zeros_array = np.zeros(5)
print("Five Zeros:", zeros_array)

ones_array = np.ones(5)
print("Five Ones:", ones_array)

even_array = np.arange(2, 11, 2)
print("Even Numbers:", even_array)

linear_array = np.linspace(0, 1, 5)
print("Linspace:", linear_array)
