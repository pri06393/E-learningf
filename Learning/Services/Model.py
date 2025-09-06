from Services.Database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, Enum
from typing import Literal
import enum
from sqlalchemy.orm import relationship

class Courses(Base):
    __tablename__ = "Courses"
    Course_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    User_id = Column(Integer, ForeignKey("User.User_id"))
    Enrollment_id = Column(Integer, ForeignKey("Enrollment.Enrollment_id"), nullable=True)
    Enrollment_id = Column
    Course_name = Column(String, unique=True, index=True)
    Course_duration = Column(Integer, index=True)
    
class Modules(Base):
    __tablename__ = "Modules"
    Module_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    User_id = Column(Integer, ForeignKey("User.User_id"))
    Course_id = Column(Integer, ForeignKey("Courses.C_id"))
    Module_name = Column(String, unique=True, index=True)
    Learning_content = Column(String,index = True)
        
class Quiz(Base):
    __tablename__ = "Quiz"
    pass

class Enrollment(Base):
    __tablename__ = "Enrollment"
    Enrollment_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    User_id = Column(Integer, ForeignKey("User.User_id"))
    
class Reviews(Base):
    __tablename__ = "Reviews"
    Review_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    Rating = Column(Integer, unique=True, index=True)  #apply restriction to limit the value upto 5 (later)
    Review = Column(String, unique=True, index=True)
    Enrollment_id = Column(Integer, ForeignKey("Enrollment.E_id"))
    

class Role(str, enum.Enum):
    Instructor = "Instructor"
    Student = "Student"
    
class User(Base):
    __tablename__ = "Users"
    User_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    Name = Column(String)
    Email = Column(String)
    Password = Column(String)
    Role = Column(Enum(Role), nullable = False, default=Role.Student)
    Age = Column(Integer)