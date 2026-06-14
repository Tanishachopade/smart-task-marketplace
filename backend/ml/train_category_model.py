# Read CSV dataset
import pandas as pd

# Convert text into numerical features
from sklearn.feature_extraction.text import TfidfVectorizer

# Classification algorithm
from sklearn.linear_model import LogisticRegression

# Save trained model
import joblib


# Load dataset
df = pd.read_csv("datasets/category_dataset.csv")

# Features (Input)
X = df["title"]

# Labels (Output)
y = df["category"]

# Convert text into numbers
vectorizer = TfidfVectorizer()

X_vectorized = vectorizer.fit_transform(X)

# Train model
model = LogisticRegression()

model.fit(X_vectorized, y)

# Save model
joblib.dump(model, "category_model.pkl")

# Save vectorizer
joblib.dump(vectorizer, "category_vectorizer.pkl")

print("Category Model Trained Successfully!")