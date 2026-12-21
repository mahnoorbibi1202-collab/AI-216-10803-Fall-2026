import pandas as pd

df = pd.read_csv("Lab10_equipment_inspections.csv")
X = df.drop(columns=["needs_inspection", "record_id"])
y = df["needs_inspection"]

print("Feature shape:", X.shape)
print("Target shape:", y.shape)
print("Features:", X.columns.tolist())
```[span_1](start_span)[span_1](end_span)[span_2](start_span)[span_2](end_span)[span_3](start_span)[span_3](end_span)
