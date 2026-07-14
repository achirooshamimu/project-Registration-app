from fastapi import APIRouter
from schemas.course import Course
from repositories.course import (
    add_course,
    get_course,
    update_course,
    delete_course,
)

router = APIRouter(prefix="/courses", tags=["courses"])

@router.get("")
def list_courses():
    courses = get_course()
    return courses

@router.post("") 
def register_course(course: Course):
    add_course(course.course_name, course.department, course.course_id) 
    return {"message": "course registered", "data": course}  

@router.put("/{id}")
def edit_course(id: int, course: Course):
    update_course(id, course.course_name, course.department, course.course_id)
    return {"message": "Course updated successfully", "course": course}


@router.delete("/{id}")
def remove_course(id: int):
    delete_course(id)
    return {"message": "Course deleted successfully"}







































