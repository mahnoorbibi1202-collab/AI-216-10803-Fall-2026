# Lab 05 — NumPy & Numerical Computing for AI

**Course:** AI-216 — Programming for Artificial Intelligence  
**Semester:** Fall 2026  
**Week:** 05  
**Topic:** NumPy Arrays, Shapes, Indexing, Vectorization, Broadcasting, Numerical Operations, and Feature Preparation

---

## **Objective**

The objective of this lab was to learn how NumPy is used for numerical computing in Artificial Intelligence. I practiced creating and manipulating arrays, performing vectorized calculations, understanding shapes, using broadcasting, and preparing numerical features for further AI applications.

I also learned how to validate numerical data, apply feature scaling, and organize a small sensor-processing workflow using separate Python modules.

---

## **Environment**

- **Python:** Python 3
- **Library:** NumPy
- **Import Convention:** `import numpy as np`
- **Other Libraries:** No Pandas, scikit-learn, or machine-learning framework used.

---

## **Concepts Practiced**

- NumPy arrays and array creation
- Array shape, dimensions, size, and dtype
- Indexing and slicing
- Reshaping arrays
- Views, aliases, and independent copies
- Vectorization and element-wise operations
- Broadcasting
- Aggregation using `mean()`, `min()`, and `max()`
- Understanding `axis=0` and `axis=1`
- Boolean masks and `np.where()`
- Feature scaling and normalization
- Matrix multiplication using `@`
- Numerical validation and finite-value checks
- Modular programming and clean code

---

## **Tasks Completed**

1. From Python Lists to NumPy Arrays
2. Shapes, Reshaping, Indexing & Slicing
3. Views, Copies & Accidental Mutation
4. Vectorization & Numerical Data Types
5. Broadcasting, Aggregations & Axis
6. Boolean Masks, Validation & `np.where()`
7. Feature Scaling & Numerical Model Calculations
8. Integrated AI-Oriented Sensor Feature Preparation

---

## **Task 1 — Array Basics**

Created a NumPy array from Python scores:

`[65, 75, 85, 95]`

Compared Python list addition with NumPy array addition.

- Python lists repeat their elements when using `+`.
- NumPy arrays perform element-wise addition.
- Added 5 to every score using vectorized operations.

Also practiced:

- `np.zeros()`
- `np.ones()`
- `np.arange()`
- `np.linspace()`

Inspected array type, shape, dimensions, size, and dtype.

---

## **Task 2 — Indexing, Shapes & Reshaping**

Worked with a sensor feature matrix containing temperature, humidity, and vibration values.

Practiced selecting:

- First observation
- Final observation's vibration score
- All temperature values
- Humidity as a 2D column
- First three observations
- Last two feature columns

Also practiced reshaping arrays from `(4,)` to `(4, 1)` and creating a `(4, 3)` matrix.

**Important Shape Results:**

- Temperature vector: `(4,)`
- Humidity column: `(4, 1)`
- Sensor matrix: `(4, 3)`

---

## **Task 3 — Views, Copies & Accidental Mutation**

Learned the difference between aliases, views, and independent copies.

- `b = a` makes both variables refer to the same array.
- `b = a[:3]` creates a view of the original array.
- `b = a[:3].copy()` creates an independent copy.

Tested these behaviors using one-dimensional and two-dimensional arrays.

**Engineering Relevance:**

Accidental mutation can change original numerical data and make AI experiments difficult to reproduce. Independent copies help protect raw data during preprocessing.

---

## **Task 4 — Vectorization & Numerical Data Types**

Converted temperatures from Celsius to Fahrenheit using two approaches:

1. Python list with a normal loop.
2. NumPy with a vectorized expression.

Compared both results to verify numerical correctness.

Also performed element-wise score adjustments and calculated minimum, maximum, and average values.

Practiced converting pixel values from `uint8` to floating-point dtype and scaling them into the range `[0, 1]`.

---

## **Task 5 — Broadcasting & Aggregation**

Worked with a feature matrix containing four samples and three numerical features.

Calculated:

- Mean of all values
- Mean of each feature column using `axis=0`
- Mean of each sample row using `axis=1`
- Minimum and maximum of each feature column

Used broadcasting to subtract feature-wise means and multiply columns by different factors.

Also tested compatible and incompatible array shapes.

**Important Shape Results:**

| Operation | Shape |
|---|---|
| Features matrix | `(4, 3)` |
| Column means | `(3,)` |
| Row means | `(4,)` |
| Row offsets | `(4,)` |
| Reshaped offsets | `(4, 1)` |

---

## **Task 6 — Boolean Masks & Conditions**

Validated confidence scores using NumPy Boolean masks.

Valid confidence values were between 0 and 1, inclusive.

Practiced:

- Boolean comparisons
- Combining conditions using `&`
- Filtering valid scores
- Counting invalid values
- Using `np.where()` for classification

Scores below `0.80` were marked as `"review"` and other valid scores were marked as `"accepted"`.

Also tested boundary values such as `0.0`, `0.80`, and `1.0`.

---

## **Task 7 — Feature Scaling & Numerical Calculations**

Practiced Min-Max scaling using:

`(x - column_min) / (column_max - column_min)`

Calculated column minimums, maximums, and spans.

Handled a constant feature safely to avoid division by zero and prevent `nan` or infinity values.

Also calculated weighted scores using:

`features @ weights + bias`

Learned the difference between element-wise multiplication (`*`) and matrix multiplication (`@`).

**Engineering Relevance:**

Feature scaling is important in machine-learning preprocessing. Scaling parameters should be learned from training data and reused for new observations.

---

## **Task 8 — Sensor Feature Preparation Pipeline**

Built a small NumPy-based sensor-processing workflow.

The dataset contained three features:

- Temperature in Celsius
- Humidity percentage
- Vibration score

The pipeline validates sensor readings, removes invalid rows, calculates feature summaries, scales numerical features, and flags readings for manual review.

**Repository Files:**

- `sensor_utils.py` — Contains reusable numerical-processing functions.
- `main.py` — Coordinates the workflow and displays results.

**Functions Implemented:**

1. `clean_sensor_rows(readings)` — Removes invalid sensor rows using Boolean masks.
2. `summarize_features(readings)` — Calculates feature-wise mean, minimum, and maximum.
3. `minmax_scale(readings)` — Scales features safely using broadcasting.
4. `flag_for_review(readings)` — Identifies readings that need manual review.

**Expected Results:**

| Check | Expected Result |
|---|---|
| Raw data shape | `(8, 3)` |
| Valid data shape | `(5, 3)` |
| Invalid rows | 3 |
| Review flags | 3 True values |
| Scaled data shape | `(5, 3)` |

The original raw sensor data remains unchanged during preprocessing.

---

## **Shape Reasoning**

Important intermediate array shapes:

- Sensor feature matrix: `(4, 3)`
- Temperature vector: `(4,)`
- Humidity column: `(4, 1)`
- Feature-wise means: `(3,)`
- Row-wise means: `(4,)`
- Reshaped row offsets: `(4, 1)`
- Weighted score output: `(3,)`
- Clean sensor data: `(5, 3)`

Understanding shapes helps prevent broadcasting and indexing errors.

---

## **Testing and Numerical Checks**

The following checks were used during the lab:

- Array creation and dtype verification
- Correct indexing and slicing
- View and copy behavior
- Comparison of loop-based and vectorized results
- Broadcasting compatibility
- Correct aggregation using axis
- Boolean mask validation
- Boundary value testing
- Safe feature scaling
- Weighted score shape verification
- Sensor pipeline validation

Used `np.allclose()` to compare floating-point results and `np.isfinite()` to check numerical values.

---

## **View vs Copy**

In Task 3, I learned that modifying a view can also modify the original array because both share the same underlying data.

Using `.copy()` creates independent data, so changes to the copied array do not affect the original.

This is important in AI preprocessing because raw data should remain protected.

---

## **Vectorization**

In Task 4, I converted Celsius temperatures into Fahrenheit using both a Python loop and a NumPy vectorized expression.

The NumPy expression performed the operation on the entire array without explicitly writing a loop.

Both implementations were compared to verify that they produced equivalent numerical results.

---

## **Sensor Pipeline Design**

**Function Responsibilities:**

- `clean_sensor_rows()` validates and filters sensor readings.
- `summarize_features()` calculates feature-wise statistics.
- `minmax_scale()` performs safe feature scaling.
- `flag_for_review()` identifies readings requiring manual review.
- `main.py` coordinates all functions and displays the summary.

**Input and Output Shapes:**

- Raw input: `(8, 3)`
- Cleaned output: `(5, 3)`
- Scaled output: `(5, 3)`
- Review flags: `(5,)`

**Why Invalid Rows Were Removed:**

Invalid sensor readings can affect numerical calculations and produce unreliable results. Therefore, only readings within the specified valid ranges were selected.

**How Constant Features Are Handled:**

A constant feature has a zero range. It is handled safely to avoid division by zero and produce finite numerical values.

**What Happens When No Valid Rows Remain:**

The summary and scaling functions raise a meaningful `ValueError` when there are no rows to process.

---

## **Challenges and Debugging**

The most challenging parts of this lab were:

- Understanding the difference between array views and independent copies.
- Understanding one-dimensional and two-dimensional array shapes.
- Learning how broadcasting works with different array dimensions.
- Understanding the difference between `axis=0` and `axis=1`.
- Handling constant features during Min-Max scaling.
- Combining multiple Boolean conditions correctly.

I used shape checks, numerical comparisons, and boundary tests to identify and correct problems.

---

## **What I Learned**

I learned how to create and manipulate NumPy arrays, inspect shapes and data types, perform vectorized calculations, use broadcasting, and apply Boolean masks.

I also learned how to scale numerical features safely, calculate weighted scores, and organize numerical processing into reusable functions.

---

## **AI Engineering Relevance**

NumPy is useful in Artificial Intelligence and numerical computing because:

- **Data Preparation:** Helps organize and clean numerical inputs.
- **Feature Processing:** Supports scaling and numerical transformations.
- **Vectorization:** Performs calculations efficiently on entire arrays.
- **Validation:** Helps identify invalid values using Boolean masks.
- **Model Calculations:** Supports weighted feature calculations and matrix operations.
- **Reproducibility:** Independent copies help protect original data.
- **Maintainability:** Modular functions make AI preprocessing workflows easier to test and update.

---

## **AI Usage Log**

### **Tool Used**

ChatGPT

### **What I Asked**

I asked for help understanding and solving the required Week 5 NumPy lab tasks and organizing the work into a GitHub-ready repository.

### **What I Used**

I used beginner-friendly explanations, Python examples, NumPy operations, testing suggestions, and README organization as a starting point.

### **What I Verified or Changed Myself**

I checked the required array shapes, numerical results, boundary cases, broadcasting operations, feature scaling, and sensor pipeline outputs. I also reviewed the code to understand the NumPy expressions and their purpose.

---

## **Repository Structure**

```text
labs/week05/
├── task01_array_basics.py
├── task02_indexing_shapes.py
├── task03_views_copies.py
├── task04_vectorization.py
├── task05_broadcasting_aggregation.py
├── task06_masks_conditions.py
├── task07_feature_calculations.py
├── task08_sensor_pipeline/
│   ├── main.py
│   └── sensor_utils.py
└── README.md
```

---

## **How to Run**

First, install NumPy if it is not already installed:

```bash
python -m pip install numpy
```

Run the individual tasks from the repository root:

```bash
python labs/week05/task01_array_basics.py
python labs/week05/task02_indexing_shapes.py
python labs/week05/task03_views_copies.py
python labs/week05/task04_vectorization.py
python labs/week05/task05_broadcasting_aggregation.py
python labs/week05/task06_masks_conditions.py
python labs/week05/task07_feature_calculations.py
```

**For Task 8:**

```bash
python labs/week05/task08_sensor_pipeline/main.py
```

---

## **Suggested Git Commits**

```bash
git add labs/week05/task01_array_basics.py labs/week05/task02_indexing_shapes.py
git commit -m "Lab05: explore NumPy arrays and shapes"

git add labs/week05/task03_views_copies.py labs/week05/task04_vectorization.py
git commit -m "Lab05: implement copies and vectorized calculations"

git add labs/week05/task05_broadcasting_aggregation.py labs/week05/task06_masks_conditions.py
git commit -m "Lab05: add broadcasting and data validation"

git add labs/week05/task07_feature_calculations.py
git commit -m "Lab05: implement scaling and weighted feature scores"

git add labs/week05/task08_sensor_pipeline/
git commit -m "Lab05: build modular sensor feature pipeline"

git add labs/week05/README.md
git commit -m "Lab05: document numerical tests and design decisions"

git push
```

---

## **Submission Checklist**

- All required Week 5 work is inside `labs/week05/`.
- All eight required tasks are completed.
- NumPy is installed and imported correctly.
- Task 1 explains Python list behavior versus NumPy array behavior.
- Task 2 demonstrates indexing, slicing, and reshaping.
- Task 3 demonstrates views, aliases, and independent copies.
- Task 4 includes loop-based and vectorized calculations.
- Task 5 explains broadcasting and axis.
- Task 6 validates confidence scores using Boolean masks.
- Task 7 handles constant features and uses matrix multiplication.
- Task 8 contains `main.py` and `sensor_utils.py`.
- Sensor pipeline produces the expected valid-row and review-flag counts.
- Important intermediate shapes and numerical results are verified.
- Original data is not unintentionally modified.
- README and AI Usage Log are included.
- Meaningful Git commits are completed and pushed to GitHub.

---

## **Expected Learning Outcomes**

After completing this lab, I can:

- Represent numerical information using NumPy arrays.
- Understand array shapes, dimensions, and data types.
- Index, slice, and reshape arrays.
- Explain views and independent copies.
- Perform vectorized numerical calculations.
- Apply broadcasting and aggregation.
- Use Boolean masks for data validation.
- Perform safe feature scaling.
- Calculate weighted scores using matrix multiplication.
- Organize numerical-processing workflows into reusable functions.
