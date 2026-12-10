
import os
import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score
)


DATA_PATH = "data/ai4i2020.csv"
MODEL_PATH = "models/model.joblib"

FEATURES = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]


def load_data():

    df = pd.read_csv(DATA_PATH)

    print("Dataset loaded successfully")
    print("Dataset shape:", df.shape)

    # Create target for failure within next 24 records.
    failures = df["Machine failure"].to_numpy()

    target = np.array([
        int(failures[i + 1:i + 25].max() > 0)
        for i in range(len(failures) - 24)
    ])

    X = df[FEATURES].iloc[:-24].copy()

    return X, target


def train_model():

    X, y = load_data()

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),

        ("classifier", RandomForestClassifier(
            n_estimators=150,
            max_depth=12,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        ))
    ])

    print("Training model...")

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    print("\nAccuracy:", accuracy_score(y_test, predictions))

    print("\nROC AUC:", roc_auc_score(y_test, probabilities))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    os.makedirs("models", exist_ok=True)

    joblib.dump(model, MODEL_PATH)

    print("\nModel saved successfully!")


if __name__ == "__main__":
    train_model()
