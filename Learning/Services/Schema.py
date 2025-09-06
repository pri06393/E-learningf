from pydantic import BaseModel, EmailStr
from typing import Optional, List
from enum import Enum

class User(BaseModel):
    Name:str
    Email:EmailStr
    Password:str
    Role: Role
    Age:int
    
class Courses(BaseModel):
    User_id:int
    Course_name :str
    Course_duration:int
    class Config:
        from_attributes = True

class CoursesRead(Courses):
    Course_id:int
    class Config:
        from_attributes = True
        
class UserCourses(BaseModel):      
    User_id:int
    courses:List[CoursesRead]=[]
    class Config:
        from_attributes = True
        
class Modules(BaseModel):
    User_id:int
    Course_id:int
    Module_name: str
    learning_content: str
    class Config:
        from_attributes = True
    
class ModulesRead(Modules):
    Module_id:int
    class Config:
        from_attributes = True
        
class CourseModuleRead(BaseModel):
    Course_id:int
    Modules:List[ModulesRead]=[]
    class Config:
        from_attributes = True

class Quiz(BaseModel):
    pass

class Enrollment(BaseModel):
    User_id:int
    Course_id:int
    class Config:
        from_attributes = True
        
class EnrollmentRead(Enrollment):
    Enrollment_id:int
    class Config:
        from_attributes = True
        
class UserEnrollment(BaseModel):
    User_id:int
    Enrollments = List[EnrollmentRead] = []
        
class Reviews(BaseModel):
    Enrollment_id:int
    Rating:int
    Review:str
    class Config:
        from_attributes = True
        
class ReviewRead(Reviews):
    Review_id:int
    E_id:int
    class Config:
        from_attributes = True
    
        
class Role(str, Enum):
    Instructor = "Instructor"
    Student = "Student"
        
