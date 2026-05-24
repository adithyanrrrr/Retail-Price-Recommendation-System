import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle

data = pd.read_csv("pricing_data.csv")

X = data[[
'demand',
'weather',
'competitor_price',
'stock',
'time'
]]

y = data['recommended_price']

model = RandomForestRegressor()

model.fit(X,y)

pickle.dump(
model,
open(
"model.pkl",
"wb"
)
)

print("Model Created")
model = RandomForestRegressor()

print("Training started...")

model.fit(X, y)

print("Training completed!")

pickle.dump(model, open("model.pkl", "wb"))

print("Model saved!")