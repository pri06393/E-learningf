from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Learning.Services import Schema, Database, Auth, Model
from Learning.Repository import Enrollment as  enrollment_repo
from Learning.Services.Auth import oauth2_scheme

router = APIRouter(prefix="/Enrollment", tags=["Enrollment"])

@router.post("/", response_model=Schema.EnrollmentRead)
def create_enrollment(enrollment: Schema.Enrollment, db: Session = Depends(Database.get_db)):
    return enrollment_repo.CreateEnrollment(enrollment, db)

@router.get("/", response_model=list[Schema.EnrollmentRead])
def list_enrollments(db: Session = Depends(Database.get_db)):
    return enrollment_repo.ListEnrollments(db)

@router.get("/{Enrollment_id}", response_model=Schema.CoursesRead)
def get_enrollment(Enrollment_id: int, db: Session = Depends(Database.get_db)):
    return enrollment_repo.GetEnrollment(Enrollment_id, db)

@router.get("/{User_id}", response_model=Schema.CoursesRead)
def get_Enrollment_by_user(User_id:int,db: Session = Depends(Database.get_db)):
    return enrollment_repo.GetEnrollmentByUser(User_id, db)