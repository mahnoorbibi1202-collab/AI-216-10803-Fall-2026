PART A:
import pandas as pd

model_names = ["baseline", "decision_tree", "linear"]
accuracy_values = [0.79, 0.87, 0.84]

series = pd.Series(accuracy_values, index=model_names)

print(series)
print(series["decision_tree"])
print(series.mean())
print(series.index)
print(series.dtype)

PART B:
experiments = [
    {"model": "baseline", "accuracy": 0.79, "latency_ms": 55},
    {"model": "decision_tree", "accuracy": 0.87, "latency_ms": 120},
    {"model": "linear", "accuracy": 0.84, "latency_ms": 68}
]

df = pd.DataFrame(experiments)

print(df)
print(df.shape)
print(df.columns)

accuracy_series = df["accuracy"]
accuracy_dataframe = df[["accuracy"]]

print(accuracy_series)
print(accuracy_dataframe)

print(type(accuracy_series))
print(type(accuracy_dataframe))
