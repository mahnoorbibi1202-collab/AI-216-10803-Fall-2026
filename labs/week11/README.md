# Lab 11 - Task 1
## Equipment Inspection Dataset Audit

### Dataset Information
- Dataset Name: Lab11_equipment_inspections.csv
- Total Rows: 240
- Total Columns: 8
- Target Column: needs_inspection

### 1. Why is record_id excluded even though it is a column in the dataset?

record_id is a unique identification number. It does not provide useful information for predicting equipment inspection. Therefore, it is excluded from the input features.

### 2. Which class is the positive class, and what does it mean?

Class 1 is the positive class. It means that the equipment needs inspection.

### 3. Why should you inspect the class distribution before selecting an evaluation metric?

We should check the class distribution to understand whether the dataset is balanced or imbalanced. This helps us select suitable evaluation metrics.

### 4. Why is dropping every row with a missing value not automatically the best solution?

Dropping every row with missing values can result in losing useful information. Instead, missing values can be handled using suitable imputation techniques.

### Feature and Target Separation

- X contains input features.
- y contains the target column needs_inspection.
- record_id is excluded from X.
-
