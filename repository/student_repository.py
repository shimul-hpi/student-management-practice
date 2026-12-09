from model.student import Student
from database import SessionLocal

class StudentRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def add_student(self, student: Student):
        self.connection.add(student)
        self.connection.flush()
        self.connection.refresh(student)
        self.connection.commit()
        return student
