import re
import joblib


def preprocess_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    text = " ".join(text.split())
    return text


# Load model
model = joblib.load("difficulty_model.pkl")

# Load vectorizer
vectorizer = joblib.load("difficulty_vectorizer.pkl")

# Test title
title = "Build Full Stack Marketplace"

# Same preprocessing used at training time
cleaned_title = preprocess_text(title)

# Convert text to vector
title_vector = vectorizer.transform([cleaned_title])

# Predict difficulty
prediction = model.predict(title_vector)

print("Predicted Difficulty:", prediction[0])
