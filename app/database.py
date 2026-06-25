import sqlite3
from contextlib import contextmanager

sqlite_file_name = "school.db"
@contextmanager
def get_db_connection():
    connection = sqlite3.connect(sqlite_file_name)
    connection.row_factory= sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()

def create_table():
    with get_db_connection() as   connection:
        connection.execute('''CREATE TABLE IF NOT EXISTS  students(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                           age INTEGER NOT NULL,
                           email TEXT NOT NULL,
                           country TEXT NOT NULL,
                           id_number INTEGER NOT NULL

                           )''') 
    with get_db_connection() as   connection: 
        connection.execute('''CREATE TABLE IF NOT EXISTS teachers(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                          name TEXT NOT NULL,
                           email TEXT NOT NULL,
                           years_experience INTEGER NOT NULL,
                           employee_id INTEGER NOT NULL   
                        )''') 
    with get_db_connection() as   connection:    
        connection.execute('''CREATE TABLE IF NOT EXISTS courses(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           course_name TEXT NOT NULL,
                           department TEXT NOT NULL,
                           course_id INTEGER NOT NULL

                         )''')  

def add_student(name,age,email,country,id_number):
    with get_db_connection() as   connection:
        connection.execute(
            'INSERT INTO students(name,age,email,country,id_number) VALUES (?,?,?,?,?)',
            (name,age,email,country,id_number),
        )


def get_students():
     with get_db_connection() as   connection:
        return connection.execute('SELECT *FROM students').fetchall()
     
def update_students(id,name,age,email,country,id_number):
     with get_db_connection() as   connection:
         connection.execute(
             '''UPDATE students SET name=?, age=?, email=?,country=? WHERE id=?''',
              (name,age,email,country,id_number,id),
         )

def delete_student(id):
    with get_db_connection() as connection:
        connection.execute("DELETE FROM students WHERE id=?"(id,))

def add_teacher(name,email,years_experience,employee_id):
     with get_db_connection() as   connection:
        connection.execute(
            'INSERT INTO teachers(name,email,years_experience,employee_id) VALUES (?,?,?,?)',
            (name,email,years_experience,employee_id,),

        )
def get_teachers():
     with get_db_connection() as   connection:
        return connection.execute('SELECT * FROM teachers').fetchall()
     
def update_teachers(id,name,email,years_experience,employee_id):
    with get_db_connection() as   connection:
         connection.execute(
             '''UPDATE teachers SET name=?,email=?,years_experience=?,employee_id=? WHERE id=?''',
              (name,email,years_experience,employee_id,id),
         )

def delete_teacher(id) :
     with get_db_connection() as connection:
        connection.execute("DELETE FROM teachers WHERE id=?"(id,))


def add_course(course_name,department,course_id):
     with get_db_connection() as   connection:    
        connection.execute(
            'INSERT INTO courses(course_name, department,course_id) VALUES (?,?,?)',
            (course_name,department,course_id),

        )
def get_course():
     with get_db_connection() as   connection:
        return connection.execute('SELECT *FROM courses').fetchall()
     
def update_course(course_name,department,course_id):
     with get_db_connection() as   connection:
         connection.execute(
             '''UPDATE courses SET course_name=?,department=?,course_id=?,WHERE id=?''',
              (course_name,department,course_id,id)
         )

def delete_course(id):
     with get_db_connection() as connection:
        connection.execute("DELETE FROM courses WHERE id=?"(id,))

     


             


        
        
     
         
        

          