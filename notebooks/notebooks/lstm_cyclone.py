import numpy as np
import pandas as pd

from sklearn.preprocessing import MinMaxScaler

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

print("TensorFlow imported successfully")

# Load dataset
df = pd.read_csv("Historical_Tropical_Storm_Tracks.csv")

print(df.head())
print(df.columns)