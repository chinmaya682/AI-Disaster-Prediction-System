import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("flood_risk_dataset_india - Copy.csv")

# Features (Input)
X = df[
    [
        "Rainfall (mm)",
        "Temperature (°C)",
        "Humidity (%)",
        "River Discharge (m³/s)",
        "Water Level (m)",
        "Elevation (m)",
        "Population Density",
        "Infrastructure",
        "Historical Floods"
    ]
]

# Target (Output)
y = df["Flood Occurred"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create Random Forest model
model = RandomForestClassifier(random_state=42)

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", round(accuracy * 100, 2), "%")

# =====================================
# Make a prediction
# =====================================

sample = [[
    150,   # Rainfall (mm)
    30,    # Temperature (°C)
    90,    # Humidity (%)
    500,   # River Discharge (m³/s)
    6,     # Water Level (m)
    100,   # Elevation (m)
    1000,  # Population Density
    1,     # Infrastructure
    1      # Historical Floods
]]

result = model.predict(sample)

print("\nPrediction Result:", result)

if result[0] == 1:
    print("Flood Risk Detected!")
else:
    print("No Flood Risk")

# =====================================
# Save model
# =====================================

with open("flood_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nModel saved successfully!")