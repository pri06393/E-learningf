from fastapi import FastAPI
from .Database import engine, SessionLocal, Base
from Learning.Services import Model
from passlib.context import CryptContext
from fastapi.responses import JSONResponse, HTMLResponse, RedirectResponse, Response
from typing import List
from Learning.Routers import learn, user,courses, enrollment, instructor,learn, quiz, reviews, student, user, Modules
from fastapi.security import OAuth2PasswordBearer
from Learning.Services import Auth

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        

Model.Base.metadata.create_all(engine)

app.include_router(learn.router)
app.include_router(user.router)
app.include_router(instructor.router)
app.include_router(student.router)
app.include_router(courses.router)
app.include_router(Modules.router)
app.include_router(quiz.router)
app.include_router(enrollment.router)
app.include_router(reviews.router)
app.include_router(user.router)










