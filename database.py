import sqlite3

DB_PATH = "students.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name       TEXT NOT NULL,
            age        INTEGER NOT NULL,
            department TEXT NOT NULL,
            gpa        REAL NOT NULL
        )
    """)
    count = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    if count == 0: 
        conn.executemany(
            "INSERT INTO students (name, age, department, gpa) VALUES (?, ?, ?, ?)",
            [("Joe", 19, "Data Science", 3.9),
             ("Aaron", 20, "Computer Science", 4.0),
             ("Elise", 18, "Artificial Intelligence", 3.6),
             ("Anya", 19, "Data Science", 3.7)],
        )
    conn.commit()
    conn.close()