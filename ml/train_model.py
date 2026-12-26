from pathlib import Path

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


# 1. Define file paths
ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT / "ml" / "sample_sales.csv"
MODEL_PATH = ROOT / "ml" / "sales_model.joblib"


# 2. Load the dataset
data = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Dataset shape:", data.shape)


# 3. Select features and target
features = [
    "category",
    "price",
    "discount_percent",
    "rating",
    "stock"
]

target = "units_sold"

X = data[features]
y = data[target]


# 4. Convert category names into numerical values
preprocessor = ColumnTransformer(
    transformers=[
        (
            "category",
            OneHotEncoder(handle_unknown="ignore"),
            ["category"]
        )
    ],
    remainder="passthrough"
)


# 5. Create the Machine Learning pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    (
        "regressor",
        RandomForestRegressor(
            n_estimators=150,
            random_state=42
        )
    )
])


# 6. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# 7. Train the model
model.fit(X_train, y_train)

print("\nModel training completed!")


# 8. Make predictions
predictions = model.predict(X_test)


# 9. Evaluate the model
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nModel Evaluation:")
print("Mean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 3))


# 10. Save the trained model
joblib.dump(model, MODEL_PATH)

print("\nModel saved successfully!")
print("Saved location:", MODEL_PATH)