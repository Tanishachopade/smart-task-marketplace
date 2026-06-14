import joblib

# Load trained model
model = joblib.load("category_model.pkl")

# Load vectorizer
vectorizer = joblib.load("category_vectorizer.pkl")

# Test task title
title = "Build React Portfolio Website"

# Convert text into numbers
title_vector = vectorizer.transform([title])

# Predict category
prediction = model.predict(title_vector)

print("Predicted Category:", prediction[0])