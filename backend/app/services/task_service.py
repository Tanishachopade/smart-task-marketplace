from sqlalchemy.orm import Session

from app.models.task import Task

from app.services.prediction_service import (
    predict_category,
    predict_difficulty
)

from app.services.category_service import (
    get_or_create_category
)


def create_task(
    db: Session,
    title: str
):

    # Predict category
    predicted_category = predict_category(title)

    # Predict difficulty
    predicted_difficulty = predict_difficulty(title)

    # Find existing category or create it
    category_obj = get_or_create_category(
        db=db,
        category_name=predicted_category
    )

    # Create task
    new_task = Task(
        title=title,
        category_id=category_obj.id,
        difficulty=predicted_difficulty
    )

    db.add(new_task)

    db.commit()

    db.refresh(new_task)

    return new_task