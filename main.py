from fastapi import FastAPI
from model.student_model import Student
from model.course_model import Course

from database import Base,engine
from controller.student_controller import router

app = FastAPI()

Base.metadata.create_all(engine)
app.include_router(router)