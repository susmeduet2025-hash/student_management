from database import SessionLocal
from model.student_model import Student

class StudentRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def add_students(self,student: Student):
        self.connection.add(student)
        self.connection.flush()
        self.connection.commit()
        self.connection.refresh(student)
        return student


    def get_all_students(self):
        return self.connection.query(Student).all()


    def delete_student(self,student_id: int):
        student=self.connection.query(Student).filter(Student.id == student_id).first()
        if student:
            self.connection.delete(student)
            self.connection.commit()
            return True
        return False

    def update_student(self, roll: str, student_payload: dict):
        student=self.connection.query(Student).filter(Student.roll == roll).first()
        if student:
            for key, value in student_payload.items():
                setattr(student, key, value)
                self.connection.commit()
                self.connection.refresh(student)
        return student



