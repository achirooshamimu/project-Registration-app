from database import get_db_connection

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