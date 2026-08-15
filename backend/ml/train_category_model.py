# Read CSV dataset
import pandas as pd

# Text cleaning
import re

# Convert text into numerical features
from sklearn.feature_extraction.text import TfidfVectorizer

# Classification algorithm
from sklearn.linear_model import LogisticRegression

# Train-test split and evaluation
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Save trained model
import joblib


# -----------------------------
# Preprocessing
# -----------------------------
# NOTE: this exact function is duplicated in prediction_service.py.
# Training and prediction must always use identical preprocessing,
# or the feature vectors won't match what the model was trained on.
def preprocess_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    text = " ".join(text.split())
    return text


# Load dataset
df = pd.read_csv("datasets/category_dataset.csv")

# Clean titles before vectorizing
df["title"] = df["title"].apply(preprocess_text)

# Features (Input) and Labels (Output)
X = df["title"]
y = df["category"]

# -----------------------------
# Train-test split (for honest evaluation only)
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

vectorizer_eval = TfidfVectorizer()
X_train_vec = vectorizer_eval.fit_transform(X_train)
X_test_vec = vectorizer_eval.transform(X_test)

eval_model = LogisticRegression(max_iter=1000)
eval_model.fit(X_train_vec, y_train)

predictions = eval_model.predict(X_test_vec)

print("=== Category Model Evaluation (held-out test set) ===")
print(f"Test set size: {len(X_test)} rows")
print(f"Accuracy: {accuracy_score(y_test, predictions):.2f}")
print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))
print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions, labels=sorted(y.unique())))
print("Labels order:", sorted(y.unique()))

# -----------------------------
# Final production model
# -----------------------------
# After honestly evaluating on the held-out split above, refit the
# vectorizer + model on the FULL cleaned dataset for deployment, so the
# shipped model benefits from every labeled example we have.
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

model = LogisticRegression(max_iter=1000)
model.fit(X_vectorized, y)

# Save model
joblib.dump(model, "category_model.pkl")

# Save vectorizer
joblib.dump(vectorizer, "category_vectorizer.pkl")

print("\nCategory Model Trained Successfully! (saved on full dataset)")
