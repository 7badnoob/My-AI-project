
from pathlib import Path

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


DATA_FILE = Path("data/training_examples.csv")
MODEL_DIR = Path("models")
MODEL_FILE = MODEL_DIR / "agriwise_classifier.joblib"


def train():
    if not DATA_FILE.exists():
        raise FileNotFoundError("Training dataset not found.")

    data = pd.read_csv(DATA_FILE)

    required = ["question_text", "crop", "problem_label", "source_id"]

    if data.empty or data[required].isnull().any().any():
        raise ValueError("Training data is empty or has missing fields.")

    counts = data["problem_label"].value_counts()

    if len(counts) < 2 or counts.min() < 4:
        raise ValueError(
            "Each disease category needs at least four examples."
        )

    X = data["question_text"]
    y = data["problem_label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        (
            "text_features",
            TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 2),
                strip_accents="unicode"
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            )
        )
    ])

    print("Training our own AgriWise classifier...")

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nTRAINING COMPLETE")
    print("Training records:", len(X_train))
    print("Testing records:", len(X_test))
    print("Disease categories:", len(counts))
    print("Test accuracy:", round(accuracy, 3))

    print("\nCLASSIFICATION REPORT")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_FILE)

    print("Model saved to:", MODEL_FILE)


if __name__ == "__main__":
    train()
