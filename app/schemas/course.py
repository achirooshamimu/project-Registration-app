from pydantic import BaseModel

class Course(BaseModel):
    course_name:str
    department:str
    course_id:int