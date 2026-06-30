from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel


class Course(BaseModel):
    id: int
    name: str
    category: str
    price: int
    mode: str


app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online",
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline",
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online",
    },
]


@app.get("/courses")
def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses,
    }


@app.get("/courses/search")
def search_courses(mode: Optional[str] = None, category: Optional[str] = None):
    filtered_courses = courses

    if mode is not None:
        filtered_courses = [course for course in filtered_courses if course["mode"] == mode]

    if category is not None:
        filtered_courses = [course for course in filtered_courses if course["category"] == category]

    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": filtered_courses,
    }


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course,
            }

    return {"message": "Không tìm thấy khóa học"}
