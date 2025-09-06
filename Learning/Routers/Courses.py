from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Learning.Services import Schema, Database, Auth, Model
from Learning.Repository import Courses as course_repo
from Learning.Services.Auth import oauth2_scheme

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/", response_model=Schema.CoursesRead)
def create_course( course: Schema.Courses, db: Session = Depends(Database.get_db)):
    return course_repo.create_course(course, db)

@router.get("/", response_model=list[Schema.CoursesRead])
def list_courses(db: Session = Depends(Database.get_db)):
    return course_repo.list_courses(db)

@router.get("/{course_id}", response_model=Schema.CoursesRead)
def get_course(course_id: int, db: Session = Depends(Database.get_db)):
    return course_repo.get_course(course_id, db)