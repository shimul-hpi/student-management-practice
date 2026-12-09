from fastapi import APIRouter, status
from schema import StudentCreate
from service.student_service import StudentService

router = APIRouter(prefix="/students", tags=["Student"])

@router.post("/student", status_code=status.HTTP_201_CREATED)
def add_student(student: StudentCreate):
    service = StudentService()
    return service.add_student_db(student)