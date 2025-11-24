from sqlalchemy.orm import Session

from app.models.Rating import Rating
from app import get_db

def save_rating(rating_data, db: Session = next(get_db())):
    try:
        db_rating = Rating(**rating_data)
        db.add(db_rating)
        db.commit()
        db.refresh(db_rating)
        return db_rating
    except Exception as e:
        print(f"Database error: {e}")
        db.rollback()
        return None
