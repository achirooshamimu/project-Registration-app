from database import get_db_connection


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