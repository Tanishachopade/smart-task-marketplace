import joblib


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

    title_vector = category_vectorizer.transform(
        [title]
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

    title_vector = difficulty_vectorizer.transform(
        [title]
    )

    prediction = difficulty_model.predict(
        title_vector
    )

    return prediction[0]