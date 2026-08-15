import re

import joblib


# -----------------------------
# Preprocessing
# -----------------------------
# Must stay identical to the preprocess_text() used in
# ml/train_category_model.py and ml/train_difficulty_model.py.
# Training and prediction always need the same cleaning steps,
# otherwise the feature vectors won't match what the model learned.
def preprocess_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    text = " ".join(text.split())
    return text


# -----------------------------
# Category Prediction Model
# -----------------------------

category_model = joblib.load(
    "ml/category_model.pkl"
)

category_vectorizer = joblib.load(
    "ml/category_vectorizer.pkl"
)


def predict_category(
    title: str
):

    cleaned_title = preprocess_text(title)

    title_vector = category_vectorizer.transform(
        [cleaned_title]
    )

    prediction = category_model.predict(
        title_vector
    )

    return prediction[0]


# -----------------------------
# Difficulty Prediction Model
# -----------------------------

difficulty_model = joblib.load(
    "ml/difficulty_model.pkl"
)

difficulty_vectorizer = joblib.load(
    "ml/difficulty_vectorizer.pkl"
)


def predict_difficulty(
    title: str
):

    cleaned_title = preprocess_text(title)

    title_vector = difficulty_vectorizer.transform(
        [cleaned_title]
    )

    prediction = difficulty_model.predict(
        title_vector
    )

    return prediction[0]