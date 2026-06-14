import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression

import joblib


# Load dataset
df = pd.read_csv(
    "datasets/difficulty_dataset.csv"
)

# Features
X = df["title"]

# Labels
y = df["difficulty"]

# Convert text into numbers
vectorizer = TfidfVectorizer()

X_vectorized = vectorizer.fit_transform(X)

# Train model
model = LogisticRegression()

model.fit(
    X_vectorized,
    y
)

# Save model
joblib.dump(
    model,
    "difficulty_model.pkl"
)

# Save vectorizer
joblib.dump(
    vectorizer,
    "difficulty_vectorizer.pkl"
)

print(
    "Difficulty Model Trained Successfully!"
)