# AI-216 — Lab 10: Machine Learning Workflows

Lab 10 executed in **Google Colab** using the equipment maintenance dataset (`needs_inspection` target, dropping `record_id` from model features). Documentation covers Tasks 1–8 (with all questions and answers) plus the Reflection Questions (1–14).

---

## Task 1 — Load and Inspect Data
Loaded the dataset in Google Colab and checked shape, columns, missing values, and class distribution before separating features (`X`, excluding `record_id` and `needs_inspection`) from target (`y`).

---

## Task 2 — Stratified Train/Test Split
Split the dataset into training and test sets using stratified sampling so class ratios remain consistent across both splits (test set: 48 records total — 32 in class `0`, 16 in class `1`).

---

## Task 3 — Baseline Classifier (`DummyClassifier`)
Trained a baseline model using `strategy="most_frequent"` to establish a reference floor.

### Questions & Answers
- **What class does the `most_frequent` strategy predict?**  
  It always predicts the majority class in the training data (class `0`).
- **Why can accuracy be misleading when classes are imbalanced?**  
  A model can achieve high accuracy simply by predicting the majority class every time while missing minority cases (e.g., baseline accuracy `0.67` with `0.00` recall on class `1`).
- **Why should a machine-learning model be compared with a baseline?**  
  A baseline acts as a sanity check to verify that the trained model learns real patterns rather than matching or underperforming a trivial rule.

---

## Task 4 — First Classifier (Numeric Logistic Regression Pipeline)
Built a numeric preprocessing and classification pipeline (`SimpleImputer(strategy="median")`, `StandardScaler`, `LogisticRegression(max_iter=1000)`) on numeric features (`temperature_c`, `vibration_mm_s`, `runtime_hours`, `days_since_service`).

### Questions & Answers
- **Why do we impute missing values?**  
  Most scikit-learn estimators cannot handle `NaN` values directly, and imputing preserves usable rows instead of dropping them.
- **Why is scaling commonly used with logistic regression?**  
  Scaling puts numeric features on comparable ranges so gradient-based optimization converges reliably and regularization stays balanced across features.
- **What do precision and recall tell you?**  
  Precision shows the share of predicted positives that are actually positive; recall shows the share of actual positives the model successfully catches.
- **Which type of prediction error could be more serious in this maintenance scenario: a false positive or a false negative? Explain your reasoning.**  
  Usually a **false negative** is more serious because missing equipment that actually needs inspection can cause unexpected breakdowns, safety hazards, or costly downtime, whereas a false positive only triggers an extra check.

---

## Task 5 — Full Preprocessing Pipeline (`ColumnTransformer` + Logistic Regression)
Combined numeric (`SimpleImputer(strategy="median")` + `StandardScaler`) and categorical (`SimpleImputer(strategy="most_frequent")` + `OneHotEncoder(handle_unknown="ignore")` on `site`, `machine_type`) pipelines inside a `ColumnTransformer` with `LogisticRegression(max_iter=1000)`.

### Questions & Answers
- **What does `ColumnTransformer` do?**  
  It applies different preprocessing pipelines to different subsets of columns (numeric vs. categorical) in parallel and merges their outputs into one feature matrix.
- **Why do we use `handle_unknown="ignore"`?**  
  So that if test or future data contains a category unseen during training, the encoder does not crash and safely ignores/zeros it out.
- **Why is it useful to place preprocessing and the estimator inside one pipeline?**  
  It keeps transformations and modeling in one reproducible workflow, prevents train/test mismatches, and simplifies deployment.
- **Why is fitting an imputer or encoder on the full dataset before splitting a poor practice?**  
  It causes data leakage because statistics from the test set leak into training, producing an unrealistically optimistic evaluation.

---

## Task 6 — Compare Another Estimator (`DecisionTreeClassifier`)
Trained a `DecisionTreeClassifier(max_depth=4, random_state=42)` using the same `preprocessor` workflow and compared all three models on the test set.

| Model | Accuracy | Precision (class 1) | Recall (class 1) | F1-score (class 1) |
| :--- | :--- | :--- | :--- | :--- |
| Baseline | `0.67` (`0.6667`) | `0.00` | `0.00` | `0.00` |
| Logistic regression | `0.73` (`0.7292`) | `0.67` | `0.38` | `0.48` |
| Decision tree | `0.67` (`0.6667`) | `0.50` | `0.50` | `0.50` |

### Questions & Answers
- **Which model performed better on the test set?**  
  **Logistic regression** performed better overall on accuracy (`0.73`) and class `1` F1-score (`0.48`), while **Decision tree** achieved higher class `1` recall (`0.50` vs. `0.38`).
- **Did the model with higher accuracy also have higher recall?**  
  **No.** Logistic regression had higher accuracy (`0.73` vs. `0.67`), but Decision tree had higher class `1` recall (`0.50` vs. `0.38`).
- **Why should model selection consider the problem's costs and not just one metric?**  
  Errors carry unequal operational and safety costs; in maintenance, missing a needed inspection (false negative) can cause breakdowns or downtime, so recall, F1-score, and cost trade-offs matter alongside accuracy.

---

## Task 7 — Predict on New Equipment Records
Loaded `Lab10_new_equipment_readings.csv`, dropped `record_id`, and generated `predicted_needs_inspection` using the fitted `model_pipeline` (model-generated predictions, not verified ground-truth maintenance labels).

### Questions & Answers
- **Why is there no accuracy score for this file?**  
  The file does not contain ground-truth `needs_inspection` labels to compare against.
- **Why must the same fitted pipeline be used for training and inference?**  
  New records must pass through the exact same imputers, scalers, encoders, and feature order learned during training to avoid train-serve skew.
- **What could happen if the input columns or their meanings change?**  
  Predictions can fail with errors or become silently unreliable/wrong because the pipeline expects the same schema, units, and definitions.
- **Why is `handle_unknown="ignore"` relevant when new records contain a category not seen during training?**  
  It prevents runtime crashes on unseen categories and safely ignores/zeros them out.

---

## Task 8 — Save the Model Workflow
Saved `model_pipeline` to `equipment_inspection_pipeline.joblib` using `joblib.dump`, reloaded it with `joblib.load`, and verified predictions on `new_X`.

### Questions & Answers
- **What is the benefit of saving the complete pipeline instead of only the classifier?**  
  It keeps imputers, scalers, encoders, and the classifier together so preprocessing and inference stay identical without retraining.
- **Why should the model file be used with compatible versions of its Python dependencies?**  
  Serialized scikit-learn/Python objects can fail to load or behave differently across incompatible library versions.
- **What information should accompany a saved model so another developer can use it correctly?**  
  Expected input columns and data types, target definition, training metrics and date, Python/library versions, and a short usage example.

---

## Reflection Questions (1–14)
1. **What is the difference between a feature and a target?**  
   Features (`X`) are the input columns used to make predictions; the target (`y`, `needs_inspection`) is the label being predicted.
2. **Why do we separate training and test data?**  
   To evaluate generalization on unseen records rather than measuring memorization of training data.
3. **What does stratified splitting preserve?**  
   The class proportion (`0` vs. `1`) across both training and test splits.
4. **What is a baseline model, and why is it useful?**  
   A simple reference model (`most_frequent`) that sets a minimum benchmark to confirm real learning.
5. **What is the difference between precision and recall?**  
   Precision measures correctness among predicted positives; recall measures coverage among actual positives.
6. **Why can accuracy be a poor metric for an imbalanced dataset?**  
   Predicting only the majority class can look high while missing minority cases (baseline: `0.67` accuracy, `0.00` recall on class `1`).
7. **What problem does `SimpleImputer` solve?**  
   It fills missing (`NaN`) values so models can train without dropping all affected rows.
8. **Why do we scale numeric features for some algorithms?**  
   Comparable feature scales help optimization converge reliably and keep regularization balanced (e.g., Logistic Regression).
9. **What is one-hot encoding?**  
   Converting categorical text columns (`site`, `machine_type`) into binary indicator columns.
10. **What is the purpose of `ColumnTransformer`?**  
    Applying column-group-specific preprocessors in parallel and merging their outputs into one matrix.
11. **How does a `Pipeline` help prevent preprocessing leakage?**  
    It fits transformers only on `X_train` during `.fit()` and applies those learned steps to `X_test`.
12. **Why should the test set not be used for repeated model selection?**  
    Repeatedly tuning against the test set causes overfitting and invalidates the final performance estimate.
13. **What is the difference between model evaluation and inference?**  
    Evaluation compares predictions against known ground-truth labels; inference generates predictions on new unlabeled data.
14. **Why should a saved model be accompanied by dependency and feature information?**  
    To ensure reproducible loading, valid input schemas, and safe maintenance decisions.
