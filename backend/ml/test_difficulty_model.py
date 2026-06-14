import joblib

# Load model
model = joblib.load(
    "difficulty_model.pkl"
)

# Load vectorizer
vectorizer = joblib.load(
    "difficulty_vectorizer.pkl"
)

# Test title
title = "Build Full Stack Marketplace"

# Convert text to vector
title_vector = vectorizer.transform(
    [title]
)

# Predict difficulty
prediction = model.predict(
    title_vector
)

print(
    "Predicted Difficulty:",
    prediction[0]
)