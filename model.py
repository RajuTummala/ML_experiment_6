import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Sample dataset
data = pd.DataFrame({
    "age": [25, 30, 35, 40],
    "income": [40000, 50000, 60000, 70000],
    "label": [0, 0, 1, 1]
})

X = data[["age", "income"]]
y = data["label"]

model = RandomForestClassifier()
model.fit(X, y)
# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)
print("Model trained and saved!")
