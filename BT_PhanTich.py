import re
from typing import List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Student Registration API")


class StudentCreate(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: str
    age: int = Field(..., ge=15, le=60)
    course: str = Field(..., min_length=2)
    phone: str = Field(..., min_length=8, max_length=15)

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 3:
            raise ValueError("full_name phải có ít nhất 3 ký tự")
        return value

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        email = value.strip()
        pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        if not re.match(pattern, email):
            raise ValueError("email không hợp lệ")
        return email

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str) -> str:
        value = value.strip()
        if not value.isdigit():
            raise ValueError("phone chỉ được chứa chữ số")
        return value


students_db: List[dict] = []


@app.post("/students")
def create_student(student: StudentCreate):
    normalized_email = str(student.email).strip().lower()

    if any(existing_student["email"].lower() == normalized_email for existing_student in students_db):
        raise HTTPException(status_code=400, detail="Email đã tồn tại trong hệ thống")

    new_student = {
        "full_name": student.full_name,
        "email": str(student.email).strip(),
        "age": student.age,
        "course": student.course,
        "phone": student.phone,
    }
    students_db.append(new_student)

    return {
        "message": "Đăng ký học viên thành công",
        "data": new_student,
    }
