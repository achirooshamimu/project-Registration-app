from database import get_db_connection
def create_table():
    with get_db_connection() as   connection:    
        connection.execute('''CREATE TABLE IF NOT EXISTS courses(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           course_name TEXT NOT NULL,
                           department TEXT NOT NULL,
                           course_id INTEGER NOT NULL

                         )''')  