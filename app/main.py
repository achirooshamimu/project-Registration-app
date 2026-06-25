from database import (create_table, add_student,get_students,delete_student,update_students,add_teacher,get_teachers,update_teachers,delete_teacher,add_course, get_course,update_course,delete_course)
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
@app.get("/")
def Home():
    return {"message":"welcome to my first server "}

class Student(BaseModel):
    name:str
    age:int
    email:str
    country:str
    id_number:int

    
@app.get("/students")
def list_students():
    students= get_students()
    return students

create_table()
@app.post("/students")
def register_student(student:Student):
    add_student(student.name,student.age,student.email,student.country,student.id_number)
    return {"message":"student registered", "student":student}


@app.put("/students/{id}")
def modify_students(id: int, student: Student):
    update_students(id, student.name, student.age, student.email, student.country, student.id_number)
    return {"message": "Student updated successfully", "student_id": id,"updated_data":student}



@app.delete("/students/{id}")
def remove_students(id: int):
    delete_student(id)
    return {"message": "Student deleted successfully"}

class Teacher(BaseModel):
    name:str
    email:str
    years_experience:int
    employee_id:int

@app.get("/teachers")
def list_teachers():
    teachers= get_teachers()
    return teachers

@app.post("/teachers")
def register_teachers(teacher:Teacher):
    add_teacher(teacher.name,teacher.email,teacher. years_experience,teacher.employee_id)
    return{"message":"teacher registered", "data":teacher}  


@app.put("/teachers/{id}")
def edit_teacher(id:int,teacher:Teacher):
    update_teachers(id,teacher.name,teacher.email,teacher.years_experience,teacher.employee_id)
    return{"message":"Teacher updated successfully","teacher":teacher}

@app.delete("/teachers/{id}")
def remove_teacher(id:int):
    delete_teacher(id)
    return {"message": "Teacher deleted successfully"}



class Course(BaseModel):
    course_name:str
    department:str
    course_id:int

@app.get("/Course")
def list_courses():
    courses=get_course()
    return courses

@app.post("/Course") 
def register_course(course:Course):
    add_course(course.course_name,course.department,course.course_id) 
    return{"message":"course registered", "data":course}  

@app.put("/courses/{id}")
def edit_course(id:int, course: Course):
    update_course(id,course.course_name,course.department,course.course_id)
    return {"message": "Course updated successfully", "course": Course}



@app.delete("/courses/{id}")
def remove_course(id:int):
    delete_course(id)
    return {"message": "Course deleted successfully"}


  





































       


