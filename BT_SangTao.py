import re
from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator


class StudentRegistration(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: str
    age: int = Field(..., ge=15, le=60)
    phone: str = Field(..., min_length=10, max_length=10)
    course: str
    note: Optional[str] = Field(None, max_length=200)

    @field_validator("full_name")
    def full_name_must_not_be_empty(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 3:
            raise ValueError("full_name phải có ít nhất 3 ký tự")
        return value

    @field_validator("email")
    def email_must_be_valid(cls, value: str) -> str:
        email = value.strip()
        pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        if not re.match(pattern, email):
            raise ValueError("email không hợp lệ")
        return email

    @field_validator("phone")
    def phone_must_be_digits(cls, value: str) -> str:
        if not value.isdigit(): 
            raise ValueError("phone chỉ được chứa chữ số")
        return value


app = FastAPI()


@app.post("/students/register")
def register_student(student: StudentRegistration):
    response_data = {
        "full_name": student.full_name,
        "email": student.email,
        "age": student.age,
        "phone": student.phone,
        "course": student.course,
        "note": student.note,
    }

    return {
        "message": "Đăng ký học viên thành công",
        "data": response_data,
    }
