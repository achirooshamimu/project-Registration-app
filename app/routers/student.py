

from fastapi import APIRouter
from schemas.student import Student
from repositories.student import(
     add_student,
     get_students,
     update_students,
     delete_student,
)


router = APIRouter(prefix="/students", tags=["students"])

@router.post("")
def register_student(student: Student):
    add_student(student.name, student.age, student.email, student.country, student.id_number)
    return {"message": "student registered", "student": student}

@router.get("")
def list_students():
    students = get_students()
    return students


@router.put("/{id}")
def modify_students(id: int, student: Student):
    update_students(id, student.name, student.age, student.email, student.country, student.id_number)
    return {"message": "Student updated successfully", "student_id": id, "updated_data": student}

@router.delete("/{id}")
def remove_students(id: int):
    delete_student(id)
    return {"message": "Student deleted successfully"}




























#