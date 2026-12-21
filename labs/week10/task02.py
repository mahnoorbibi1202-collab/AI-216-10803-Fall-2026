## Task 2 :
​## 1. What is the purpose of the training set?
Answer: To fit/train the model on labeled data so it learns the patterns and relationships between the input features and the target (needs_inspection).
​## 2. What is the purpose of the test set?
Answer: To evaluate the model's generalization on unseen records that were not used during training.
​## 3. Why is stratify=y useful for a classification problem?
Answer: It preserves the same class proportions (0 and 1) in both the training and test splits, preventing skewed evaluation or severe class imbalance in either set.
​## 4. Why should the test set not be used repeatedly to tune the model?
Answer: Repeatedly tuning on the test set causes data leakage and overfitting to that split, making the final performance estimate overly optimistic and unreliable.
