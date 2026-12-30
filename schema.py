from typing import Optional

from pydantic import BaseModel


class StudentCreate(BaseModel):
    name: str
    age: int
    email: str
    roll: str



class StudentResponse(BaseModel):
    id: int
    name:str
    age:int
    email:str
    roll:str

    class Config:
        from_attributes=True

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    email: Optional[str] = None





