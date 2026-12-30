from _pydatetime import datetime

from sqlalchemy import Column, Integer, String,DateTime
from database import Base


class Student(Base):
    __tablename__="students"
    id = Column(Integer,primary_key=True,autoincrement=True)
    name=Column(String(100),nullable=False)
    age=Column(Integer,nullable=False)
    email=Column(String(100),nullable=False)
    roll=Column(String(100),nullable=False,unique=True)
    created_at=Column(DateTime,default=datetime.now())
    updated_at=Column(DateTime,default=datetime.now(),onupdate=datetime.now())

