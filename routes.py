from fastapi import APIRouter, HTTPException
from models import Student
from database import get_connection, dict_from_row

router = APIRouter()


@router.get("/students", status_code=200)
def get_all_students():
    conn = get_connection()
    rows = [dict_from_row(row) for row in conn.execute("SELECT * FROM students").fetchall()]
    students = {"students": rows, "count": len(rows)}
    conn.close()
    return students

@router.get("/students/by-major", status_code=200)
def get_students_by_major(major: str):
    conn = get_connection()
    rows = [dict_from_row(row) for row in conn.execute("SELECT * FROM students WHERE major = ?", (major,)).fetchall()]
    students = {"students": rows, "count": len(rows), "major": major}
    conn.close()
    return students

@router.get("/students/by-gpa", status_code=200)
def get_students_by_gpa(min_gpa: float):
    if min_gpa < 0 or min_gpa > 4.0:
        raise HTTPException(status_code=400, detail="GPA must be between 0.0 and 4.0")
    conn = get_connection()
    rows = [dict_from_row(row) for row in conn.execute("SELECT * FROM students WHERE gpa >= ?", (min_gpa,)).fetchall()]
    students = {"students": rows, "count": len(rows), "min_gpa": min_gpa}
    conn.close()
    return students

@router.get("/students/{student_id}", status_code=200)
def get_student(student_id: int):
    conn = get_connection()
    student = dict_from_row(conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone())
    conn.close()
    if student:
        return student
    raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")


@router.post("/students", status_code=201)
def create_student(student: Student):
    if not student.name or not student.name.strip():
        raise HTTPException(status_code=400, detail="Name is required")
    if not student.major or not student.major.strip():
        raise HTTPException(status_code=400, detail="Major is required")
    if student.gpa < 0.0 or student.gpa > 4.0:
        raise HTTPException(status_code=400, detail="GPA must be between 0.0 and 4.0")
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO students (name, email, major, gpa, enrollment_year) VALUES (?, ?, ?, ?, ?)",
        (student.name, student.email, student.major, student.gpa, student.enrollment_year)
    )
    
    conn.commit()
    
    created_student = dict_from_row(conn.execute("SELECT * FROM students WHERE id = ?", (cursor.lastrowid,)).fetchone())
    
    conn.close()
    return created_student
    

@router.put("/students/{student_id}", status_code=200)
def update_student(student_id: int, student: Student):
    if not student.name or not student.name.strip():
        raise HTTPException(status_code=400, detail="Name is required")
    if not student.major or not student.major.strip():
        raise HTTPException(status_code=400, detail="Major is required")
    if student.gpa < 0.0 or student.gpa > 4.0:
        raise HTTPException(status_code=400, detail="GPA must be between 0.0 and 4.0")
    conn = get_connection()
    cursor = conn.execute(
        "UPDATE students SET name = ?, email = ?, major = ?, gpa = ?, enrollment_year = ? WHERE id = ?",
        (student.name, student.email, student.major, student.gpa, student.enrollment_year, student_id)
)
    conn.commit()
    
    if cursor.rowcount == 1:
        updated_student = dict_from_row(conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone())
        conn.close()
        return updated_student
    conn.close()
    
    raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")

@router.delete("/students/{student_id}", status_code=200)
def delete_student(student_id: int):
    conn = get_connection()
    cursor = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    
    if cursor.rowcount == 1:
        conn.close()
        return {"message": "Student deleted successfully"}
    conn.close()
    
    raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")