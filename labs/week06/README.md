# Week 06 – Python Programming for AI

## **Task 1: Python Collections to Pandas**

### **Part A: Create a Series**
- Created a Pandas Series using Python data.
- Worked with AI model names and their accuracy values.
- Used Python collections to organize data.

### **Part B: Create a DataFrame**
- Created a DataFrame using Pandas.
- Stored AI model performance information.
- Worked with model accuracy and latency values.

### **Tools Used**
- Python
- Pandas

---

## **Task 2: Load and Inspect a Real Dataset**

### **Dataset**
- **Dataset Name:** penguins.csv
- Used the Penguins dataset for data analysis.
- Loaded the CSV file using Pandas.

### **Part A: Load Dataset**
- Loaded the Penguins dataset into Python using Pandas.

### **Part B: Inspect Dataset**
- Checked dataset information using `info()`.
- Generated statistical summaries using `describe()`.
- Checked missing values.
- Counted penguin species.
- Calculated average body mass.

### **Part C: Data Transformation**
- Used the `assign()` function.
- Created a new column `body_mass_kg`.
- Created a new column `flipper_length_cm`.
- Created a new column `bill_ratio`.

### **Tools Used**
- Python
- Pandas
- CSV Dataset
### Task 3 – Selecting Rows and Columns

### Part A – Column Selection

- Selected the species column as a Series.
- Selected species, island, and body_mass_g columns together as a DataFrame.
- Printed the shapes and data types of both selections.

### Part B – .iloc Versus .loc

- Selected the first five rows using .iloc.
- Selected the first three rows and first two columns using .iloc.
- Used .loc to select rows where species is equal to Gentoo.
- Checked the index labels of the filtered result.
- Selected the first record using its position and actual index label.
- Created a reset-index copy using .reset_index(drop=True).

#### Concepts Learned

- Selecting columns from a DataFrame.
- Difference between Series and DataFrame.
- Difference between .loc and .iloc.
- Understanding index labels and row positions.
- Resetting DataFrame indexes.

### Task 4 — Filtering Real Record

### Part A — Single Conditions

1. Filtered all penguins from Biscoe Island.
2. Selected penguins with body mass greater than or equal to 4500.
3. Selected all Adelie penguins.

### Part B — Compound Conditions

1. Selected Gentoo penguins with body mass greater than or equal to 5000.
2. Selected penguins from Dream or Biscoe Island.
3. Selected penguins with flipper length greater than or equal to 200 and body mass less than 4500.

### Part C — Safe Subset

Created a copy of a filtered DataFrame and added a Boolean column named "heavy_penguin". Verified that the original DataFrame was not changed.

### Task 5 — Data Types and Column Transformations

### Part A — Numeric Text Is Not Always Numeric

1. Created an intentionally messy DataFrame.
2. Inspected data types and missing values.
3. Created a copy before transforming.
4. Standardized species names by removing extra spaces and using consistent capitalization.
5. Converted mass_text into numeric values using "pd.to_numeric(errors="coerce")".
6. Invalid text became NaN, and None remained missing.

### Part B — Feature Columns on the Real Dataset

Loaded the penguins.csv dataset and created a copy.

Added three new columns:

- body_mass_kg = body_mass_g / 1000
- flipper_length_cm = flipper_length_mm / 10
- bill_ratio = bill_length_mm / bill_depth_mm

Bill ratio is calculated only when the denominator is present and positive.

### Part C — Clear Transformations

1. Which transformations are vectorized?

Species cleaning, numeric conversion, unit conversions, and bill ratio calculations use Pandas operations.

2. Why does unit conversion belong in a named column?

Named columns make data easier to understand and avoid unexplained numbers in formulas.

3. Why should a DataFrame be copied before transformation?

A copy protects the original data from unwanted changes.

### Concepts Used

- Pandas DataFrame
- ".str.strip()"
- ".str.title()"
- "pd.to_numeric()"
- Missing Values
- Vectorization
- ".assign()"
- ".copy()"
