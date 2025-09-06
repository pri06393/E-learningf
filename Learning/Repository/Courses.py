from sqlalchemy.orm import Session
from Learning.Services import Model, Schema,  Database
from fastapi import Depends

def create_course(course: Schema.Courses, db: Session= Depends(Database.get_db)):
    new_course = Model.Courses(
        User_id = course.User_id,
        Course_name = course.Course_name,
        Course_duration=course.Course_duration
    )
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course

def list_courses(db: Session):
    return db.query(Model.Courses).all()

def get_course(course_id: int, db: Session):
    return db.query(Model.Courses).filter(Model.Courses.Course_id == course_id).first()