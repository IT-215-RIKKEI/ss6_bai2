from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class Student(BaseModel):
    code: str
    name: str
    email: str
    age: int

@app.post("/students")
def create_student(student: Student):
    if student.name == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")

    if student.email == "":
        raise HTTPException(status_code=400, detail="Email cannot be empty")

    if student.age <= 0:
        raise HTTPException(status_code=400, detail="Age must be greater than 0")

    for item in students:
        if item["code"] == student.code:
            raise HTTPException(status_code=400, detail="Code already exists")

    new_student = {
        "id": len(students) + 1,
        "code": student.code,
        "name": student.name,
        "email": student.email,
        "age": student.age
    }

    students.append(new_student)

    return {
        "message": "Create student successfully",
        "data": new_student
    }

@app.get("/students")
def get_students(keyword: str = None, min_age: int = None, max_age: int = None):
    result = []

    for item in students:
        if keyword:
            if keyword.lower() not in item["name"].lower() and keyword.lower() not in item["code"].lower() and keyword.lower() not in item["email"].lower():
                continue

        if min_age is not None:
            if item["age"] < min_age:
                continue

        if max_age is not None:
            if item["age"] > max_age:
                continue

        result.append(item)

    return result

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for item in students:
        if item["id"] == student_id:
            return item

    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student.name == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")

    if student.email == "":
        raise HTTPException(status_code=400, detail="Email cannot be empty")

    if student.age <= 0:
        raise HTTPException(status_code=400, detail="Age must be greater than 0")

    for item in students:
        if item["code"] == student.code and item["id"] != student_id:
            raise HTTPException(status_code=400, detail="Code already exists")

    for item in students:
        if item["id"] == student_id:
            item["code"] = student.code
            item["name"] = student.name
            item["email"] = student.email
            item["age"] = student.age

            return {
                "message": "Update student successfully",
                "data": item
            }

    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for item in students:
        if item["id"] == student_id:
            students.remove(item)
            return {
                "message": "Delete student successfully"
            }

    raise HTTPException(status_code=404, detail="Student not found")