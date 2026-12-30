from sqlalchemy import Column, Integer, String
from database import Base

class Course(Base):
    __tablename__="courses"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name=Column(String(100),nullable=False)
    age=Column(Integer,nullable=False)
    email=Column(String(100),nullable=False)
    roll=Column(String(100),nullable=False,unique=True)

