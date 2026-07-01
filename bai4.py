# câu 1:
# Input của bài toán là gì?
# - API: POST /students
# - Request Body dạng JSON gồm:
#   + full_name
#   + email
#   + age
#   + course
#   + phone

# câu 2:
# Output thành công và thất bại
# - Thành công:
#   + Thêm học viên vào hệ thống
#   + Trả về thông tin học viên vừa thêm
#
# - Thất bại:
#   + Thiếu trường bắt buộc
#   + full_name dưới 3 ký tự
#   + Email sai định dạng
#   + Email đã tồn tại

# Giải pháp 1:
# Dùng Pydantic Model để validate dữ liệu
# Kiểm tra email trùng bằng vòng lặp

# Giải pháp 2:
# Không dùng Pydantic
# Nhận dữ liệu bằng dict, tự kiểm tra từng trường bằng if

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

students = [
    {
        "full_name": "Existing User",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "python",
        "phone": "0123456789"
    }
]
class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str
@app.post("/students")
def create_student(student: Student):
    for s in students:
        if s["email"] == student.email:
            raise HTTPException(
                status_code=400,
                detail="Email đã tồn tại trong hệ thống"
            )
    students.append(student.model_dump())
    return student