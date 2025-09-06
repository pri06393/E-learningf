from sqlalchemy.orm import Session
from Learning.Services import Model, Schema,  Database
from fastapi import Depends

def CreateUser(user: Schema.User, db: Session= Depends(Database.get_db)):
    new_user = Model.User(
        Name = user.Name,
        Email = user.Email,
        Password = user.Password,
        Role = user.Role,
        Age = user.Age
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def ListReviews(db: Session):
    return db.query(Model.User).all()

def GetReview(User_id: int, db: Session):
    return db.query(Model.User).filter(Model.User.User_id == User_id).first()