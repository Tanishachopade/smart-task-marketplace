import re
import joblib


def preprocess_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    text = " ".join(text.split())
    return text


# Load trained model
model = joblib.load("category_model.pkl")

# Load vectorizer
vectorizer = joblib.load("category_vectorizer.pkl")

# Test task title
title = "Build React Portfolio Website"

# Same preprocessing used at training time
cleaned_title = preprocess_text(title)

# Convert text into numbers
title_vector = vectorizer.transform([cleaned_title])

# Predict category
prediction = model.predict(title_vector)

print("Predicted Category:", prediction[0])
