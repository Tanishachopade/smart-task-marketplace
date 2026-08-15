from sqlalchemy.orm import Session

from app.models.category import Category


def get_or_create_category(
    db: Session,
    category_name: str
):

    category = db.query(Category).filter(
        Category.name == category_name
    ).first()

    if not category:

        category = Category(
            name=category_name
        )

        db.add(category)

        db.commit()

        db.refresh(category)

    return category