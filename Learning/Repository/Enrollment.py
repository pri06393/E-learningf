from sqlalchemy.orm import Session
from Learning.Services import Model, Schema,  Database
from fastapi import Depends

def CreateEnrollment(enrollment: Schema.Enrollement, db: Session= Depends(Database.get_db)):
    new_enrollment = Model.Enrollment(
        User_id = enrollment.User_id,
        Course_id = enrollment.Course_id
    )
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    return new_enrollment

def ListEnrollments(db: Session):
    return db.query(Model.Enrollment).all()

def GetEnrollment(Enrollment_id: int, db: Session):
    return db.query(Model.Enrollment).filter(Model.Enrollment.Enrollment_id == Enrollment_id).first()

def GetEnrollmentByUser(User_id:int, db: Session):
    return db.query(Model.Enrollment).filter(Model.Enrollment.User_id == User_id).first()