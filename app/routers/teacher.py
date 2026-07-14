from fastapi import APIRouter
from schemas.teacher import Teacher
from repositories.teacher import (
    add_teacher,
    get_teachers,
    update_teachers,
    delete_teacher,
)

router = APIRouter(prefix="/teachers", tags=["teachers"])

@router.get("")
def list_teachers():
    teachers = get_teachers()
    return teachers

@router.post("")
def register_teachers(teacher: Teacher):
    add_teacher(teacher.name, teacher.email, teacher.years_experience, teacher.employee_id)
    return {"message": "teacher registered", "data": teacher}  

@router.put("/{id}")
def edit_teacher(id: int, teacher: Teacher):
    update_teachers(id, teacher.name, teacher.email, teacher.years_experience, teacher.employee_id)
    return {"message": "Teacher updated successfully", "teacher": teacher}

@router.delete("/{id}")
def remove_teacher(id: int):
    delete_teacher(id)
    return {"message": "Teacher deleted successfully"}

