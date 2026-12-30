import sqlite3

conn = sqlite3.connect('student.db')
cursor = conn.cursor()
cursor.execute(
    """Create table users( id Integer primary key,name text
)
    """
)
conn.commit()
conn.close()