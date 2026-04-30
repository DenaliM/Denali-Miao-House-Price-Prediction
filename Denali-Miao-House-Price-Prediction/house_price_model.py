# ==============================
# House Price Prediction Project
# ITCS-3156-001
# ==============================

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

import matplotlib.pyplot as plt


# Load Dataset
df = pd.read_csv("UK_House_Price_Prediction_dataset_2015_to_2024.csv")

print("Dataset Shape:", df.shape)
print(df.head())


# Data Cleaning
# Drop columns that are not useful
drop_cols = ["street", "postcode"]
df = df.drop(columns=[col for col in drop_cols if col in df.columns])


# Encode Categorical Data
label_encoders = {}

categorical_cols = df.select_dtypes(include=["string"]).columns

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le


# Define Features & Target
X = df.drop("price", axis=1)
y = df["price"]


# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# Linear Regression Model
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

lr_preds = lr_model.predict(X_test)


# Random Forest Model
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

rf_preds = rf_model.predict(X_test)


# Evaluation Function
def evaluate_model(name, y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))

    print(f"\n{name} Results:")
    print("MAE:", mae)
    print("RMSE:", rmse)


evaluate_model("Linear Regression", y_test, lr_preds)
evaluate_model("Random Forest", y_test, rf_preds)


# Visualization
plt.figure()
plt.scatter(y_test, lr_preds, alpha=0.5)
plt.title("Linear Regression: Actual vs Predicted")
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.show()

plt.figure()
plt.scatter(y_test, rf_preds, alpha=0.5)
plt.title("Random Forest: Actual vs Predicted")
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.show()


# Feature Importance (Random Forest)
importances = rf_model.feature_importances_
features = X.columns

plt.figure()
plt.barh(features, importances)
plt.title("Feature Importance (Random Forest)")
plt.show()
