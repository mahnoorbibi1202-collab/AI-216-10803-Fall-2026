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

### Task 6 — Basic Data-Quality Inspection

### Part A — Audit the Original Data

### The program checks:

1. Total number of records.
2. Missing values in each column using ".isna().sum()".
3. Exact duplicate rows using ".duplicated().sum()".
4. Missing values in the sex column.
5. Nonpositive measurements (less than or equal to zero) in four numerical columns.
6. Categories found in species and island.

### Part B — Verify Your Checks Can Find Problems

### Created a separate copy of five records and introduced:

- One negative body mass.
- One unexpected species name ("UnknownSpecies").
- One duplicate row.

Ran the checks again to verify that the introduced problems were detected.

Note: The original "data/penguins.csv" file was not modified. Only the separate test copy was changed.

### Part C — Interpret the Findings

1. What is the difference between an exact duplicate row and two penguins sharing the same species?

An exact duplicate row has all values identical. Two penguins can have the same species but different measurements and records.

2. Why is a missing value different from an invalid negative measurement?

A missing value means information is unavailable, while a negative measurement is an invalid recorded value.

3. Why might dropping every row with a missing sex field be unnecessary for an analysis that uses only body measurements?

Because body measurements may still be available and useful even if the sex value is missing.

### Concepts Used

- ".isna()"
- ".sum()"
- ".duplicated()"
- Data Validation
- Data Quality
- Missing Values
- DataFrame Copying
- Data Preservation
- 
### Task 7 — Aggregation and Grouped Summaries

### Part A — Overall Summaries

### Calculated the following:

1. Total number of penguin records.
2. Average and median body mass.
3. Minimum and maximum flipper length.
4. Number of non-missing body mass records.

### Part B — Frequency Tables

Used ".value_counts()" to calculate:

1. Number of penguins of each species.
2. Number of observations on each island.
3. Number of observations for each sex value, including missing values using "dropna=False".

### Part C — Grouping

Used "groupby()" and named "agg()" outputs to create:

1. Per-species summary with record count, mean body mass, and mean flipper length.
2. Per-island summary with observation count and mean body mass.
3. Grouped summary by species and island with record count and mean body mass.

One report was sorted by mean body mass in descending order.

### Important Distinction

What is the difference between ".size()" and ".count()"?

".size()" counts all rows in a group, including rows with missing values.

".count()" counts only non-missing values in a particular column.

Therefore, their results can be different when a group contains missing numerical measurements.

### Verification

The species frequency counts should add up to 344 records in the original, unfiltered dataset.

### Concepts Used

- ".mean()"
- ".median()"
- ".min()"
- ".max()"
- ".count()"
- ".size()"
- ".groupby()"
- ".agg()"
- ".value_counts()"
- ".sort_values()"

### Task 8 — Integrated Penguin Data Inspection & Feature Table

### 1. Introduction

This project is about inspecting penguin data, checking data quality, preparing useful features, and creating a summary based on species.

The project uses Python and Pandas to process the original penguin dataset.

### 2. Project Structure

task08_penguin_pipeline/
│
├── main.py
├── quality.py
└── transform.py

### 3. Files Description

quality.py

- Checks missing values.
- Counts exact duplicate rows.
- Detects invalid numerical measurements.

transform.py

- Creates a separate copy of the original data.
- Removes records with missing or non-positive numerical measurements.
- Converts body mass from grams to kilograms.
- Calculates bill ratio.
- Creates a species-wise summary.

main.py

- Loads the original CSV dataset.
- Calls quality checking functions.
- Prepares the feature table.
- Creates species summaries.
- Exports two CSV files.
- Verifies the saved files.

### 4. Engineering Questions

Q1. Which fields did your program require and why?

The program requires four numerical fields:

- bill_length_mm
- bill_depth_mm
- flipper_length_mm
- body_mass_g

These fields are required because they contain the body measurements needed for numerical analysis and feature creation.

Q2. Why did you preserve records with a missing sex value?

I preserved records with missing sex values because sex is not required for our numerical analysis. Removing these records would cause unnecessary data loss.

Q3. Why use functions and separate modules instead of one long script?

Functions and separate modules make the code easier to understand, manage, test, and reuse. Each file performs a specific task.

Q4. Why must raw and transformed CSVs remain distinguishable?

The original CSV contains the raw data, while the transformed CSV contains cleaned data and new features. Keeping them separate protects the original dataset and makes the process reproducible.

Q5. What could go wrong if future code assumes the table contains no missing values at all?

The program may produce errors or incorrect results if it encounters missing values. Therefore, missing values should always be checked before processing data.

Q6. If this data were used to train an ML model in Week 10, which column might be the label, and which columns might be features?

The species column could be used as the label because the model would predict the penguin species.

The numerical measurement columns, such as bill length, bill depth, flipper length, and body mass, could be used as features.

### 5 . Expected Results

Checkpoint| Expected Result
Original dataset| 344 rows × 8 columns
Valid numerical records| 342
Invalid measurements| 0
Prepared feature table| 342 rows
Species summary| 3 rows

### 6. Output Files

The program creates two CSV files:

1. "penguins_features.csv"
2. "species_summary.csv"
