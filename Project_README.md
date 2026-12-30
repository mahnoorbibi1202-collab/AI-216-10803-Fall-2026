# 🌧️ Rainfall Prediction Using Machine Learning

# 📌 Project Overview

This project is based on predicting rainfall using Machine Learning techniques. It uses the Australia Weather Dataset to predict whether it will rain tomorrow or not.

The main purpose of this project is to analyze weather conditions and train machine learning models to make rainfall predictions.

#  🎯 Objectives

- To analyze weather data.
- To clean and preprocess the dataset.
- To handle missing values.
- To train different Machine Learning models.
- To compare model performance.
- To predict rainfall for the next day.

# 📂 Dataset Information

# Dataset Name:
Australia Weather Dataset

# File Name:
"weatherAUS.csv"

The dataset contains weather information from different locations in Australia.

- Original Rows: 145,460
- Original Columns: 23
- Cleaned Rows: 142,193
- Cleaned Columns: 21

# Important Features

- Date
- Location
- MinTemp
- MaxTemp
- Rainfall
- Evaporation
- Sunshine
- WindGustSpeed
- WindSpeed9am
- WindSpeed3pm
- Humidity9am
- Humidity3pm
- Pressure9am
- Pressure3pm
- Cloud9am
- Cloud3pm
- Temp9am
- Temp3pm
- RainToday
- RainTomorrow

# Target Variable: 
RainTomorrow

The target variable contains two classes:

- Yes = Rain
- No = No Rain

# 🛠️ Technologies and Libraries

# The following tools and libraries were used:

- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

# 🔄 Project Workflow

# Step 1: Data Loading

The Australia Weather Dataset was loaded using Pandas.

The dataset was successfully loaded from "weatherAUS.csv".

# Step 2: Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the dataset.

# It included:

- Dataset shape
- Column names
- Dataset information
- Data types
- Missing values

# Step 3: Data Cleaning

# Missing values were handled using:

- Median for numerical columns.
- Mode for categorical columns.

Rows with missing target values were removed.

# After cleaning:

- Remaining missing values: 0
- New dataset shape: 142,193 rows and 21 columns.

# Step 4: Data Transformation

Categorical values were converted into numerical values.

- RainTomorrow was converted into binary values.
- Yes = 1
- No = 0
- One-hot encoding was applied to categorical features.

# Final transformed data:

- Input features: 62
- Output variable: RainTomorrow

# Step 5: Train-Test Split

The dataset was divided into training and testing sets.

- Training Data: 113,754 rows
- Testing Data: 28,439 rows
- Test Size: 20%
- Random State: 42

# Step 6: Model Training

# Three Machine Learning algorithms were trained:

1. Logistic Regression
2. Decision Tree
3. Random Forest

# Step 7: Model Evaluation

# Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score

# 📊 Model Performance Comparison

Algorithm| Accuracy| Precision| Recall| F1 Score
Logistic Regression| 79.01%| 52.15%| 77.36%| 62.30%
Decision Tree| 78.37%| 51.74%| 52.22%| 51.98%
Random Forest| 85.26%| 78.04%| 47.67%| 59.19%

Best Accuracy: Random Forest (85.26%)

Random Forest achieved the highest accuracy among the three trained models.

# 📈 Model Accuracy Visualization

A bar chart was created to compare the accuracy of all three Machine Learning algorithms.

The chart shows that Random Forest achieved the highest accuracy, followed by Logistic Regression and Decision Tree.

# 📉 Confusion Matrix

Confusion matrices were generated for all three models to evaluate their prediction performance.

The confusion matrix of Random Forest contains:

| Predicted No Rain| Predicted Rain
Actual No Rain| 21,209| 855
Actual Rain| 3,336| 3,039

This matrix shows the correct and incorrect predictions made by the Random Forest model.

# 🌦️ Final Rainfall Prediction

The trained Random Forest model was used for the final rainfall prediction.

# Sample Prediction Result

- Prediction: No Rain Tomorrow
- No Rain Probability: 76.0%
- Rain Probability: 24.0%

The model predicts that there is a 76% probability of no rainfall and a 24% probability of rainfall for the sample input.

# ⭐ Feature Importance

Feature importance was calculated using the Random Forest model.

The top 10 important features are:

Feature| Importance
Humidity3pm| 0.146250
Sunshine| 0.065473
Pressure3pm| 0.062142
Humidity9am| 0.058883
Pressure9am| 0.055603
WindGustSpeed| 0.053625
Temp3pm| 0.048006
Cloud3pm| 0.046389
MaxTemp| 0.046346
MinTemp| 0.046017

Humidity3pm is the most important feature in the model according to the feature importance results.

A horizontal bar chart was also created to visualize the top 10 important features.

# 🏁 Conclusion

In this project, we developed a Weather Prediction Machine Learning model using the Australia Weather Dataset.

We performed data cleaning, preprocessing, exploratory data analysis, visualization and model training using different Machine Learning algorithms.

The models were compared using accuracy, precision, recall and F1 score.

Random Forest achieved the highest accuracy of 85.26%.

The model predicts rainfall based on weather features and helps us understand the practical applications of Machine Learning in weather forecasting.
