import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# -------------------------
# Load dataset
# -------------------------
df = pd.read_csv("Historical_Tropical_Storm_Tracks.csv")

print("Dataset Preview:")
print(df.head())

print("\nColumns:")
print(df.columns)

# -------------------------
# Features & Target
# -------------------------
X = df[["LAT", "LONG", "WIND_KTS", "PRESSURE"]]
y = df["CAT"]

# -------------------------
# Train-Test Split
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nData Split Done!")

# -------------------------
# Model
# -------------------------
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# -------------------------
# Training
# -------------------------
model.fit(X_train, y_train)

print("\n✅ Model Trained Successfully!")

# -------------------------
# Accuracy
# -------------------------
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", round(accuracy * 100, 2), "%")

# -------------------------
# Prediction
# -------------------------
sample = [[15.5, 85.2, 120, 980]]

result = model.predict(sample)

print("\nPrediction Result:")
print("Cyclone Category:", result[0])

# -------------------------
# Save model
# -------------------------
with open("cyclone_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\n✅ Model saved as cyclone_model.pkl")