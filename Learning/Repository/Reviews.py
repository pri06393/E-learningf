from sqlalchemy.orm import Session
from Learning.Services import Model, Schema,  Database
from fastapi import Depends

def CreateReviews(review: Schema.Reviews, db: Session= Depends(Database.get_db)):
    new_review = Model.Reviews(
        Enrollment_id = review.Enrollment_id,
        Rating = review.Rating,
        Review = review.Review
    )
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review

def ListReviews(db: Session):
    return db.query(Model.Reviews).all()

def GetReview(Review_id: int, db: Session):
    return db.query(Model.Reviews).filter(Model.Reviews.Review_id == Review_id).first()