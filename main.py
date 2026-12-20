import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from database import get_connection, init_db

app = FastAPI(title="Student API")
init_db()

class StudentIn(BaseModel):
    name: str = Field(min_length=1)
    age: int = Field(ge=15, le=60)
    department: str = Field(min_length=1)
    gpa: float = Field(ge=0, le=4)

@app.post("/students", status_code=201)
def add_student(student: StudentIn):
    try:
        conn = get_connection()
        exists = conn.execute(
            "SELECT 1 FROM students WHERE name=? AND age=? AND department=? AND gpa=?",
            (student.name, student.age, student.department, student.gpa),
        ).fetchone()
        if exists:
            conn.close()
            raise HTTPException(status_code=409, detail="Student already exists")
        cur = conn.execute(
            "INSERT INTO students (name, age, department, gpa) VALUES (?, ?, ?, ?)",
            (student.name, student.age, student.department, student.gpa),
        )
        conn.commit()
        new_id = cur.lastrowid
        conn.close()
    except sqlite3.Error:
        raise HTTPException(status_code=500, detail="Database error")
    return {"message": "Student added successfully", "student_id": new_id}

@app.get("/students")
def get_students():
    try:
        conn = get_connection()
        rows = conn.execute("SELECT * FROM students").fetchall()
        conn.close()
    except sqlite3.Error:
        raise HTTPException(status_code=500, detail="Database error")
    if not rows:
        raise HTTPException(status_code=404, detail="No records found")
    return [dict(r) for r in rows]