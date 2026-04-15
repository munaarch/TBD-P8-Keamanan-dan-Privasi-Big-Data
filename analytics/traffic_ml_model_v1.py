import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load data
df = pd.read_csv('data/clean/traffic_smartcity_clean_v1.csv')

# Convert datetime
df['datetime'] = pd.to_datetime(df['datetime'])

# Feature engineering
df['hour'] = df['datetime'].dt.hour
df['day'] = df['datetime'].dt.dayofweek
df['lag1'] = df['traffic'].shift(1)

# Drop missing values
df = df.dropna()

# Split features and target
X = df[['hour', 'day', 'lag1']]
y = df['traffic']

# Train model
model = RandomForestRegressor()
model.fit(X, y)

# Save model
joblib.dump(model, 'models/traffic_model_v1.pkl')

print("Model berhasil disimpan")