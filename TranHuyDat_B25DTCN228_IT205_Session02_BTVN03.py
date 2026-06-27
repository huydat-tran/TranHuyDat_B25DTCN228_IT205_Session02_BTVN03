# 1. Input:
# - Danh sách (list) sinh viên có sẵn trong hệ thống (dạng dictionary).
# - Request HTTP: Method GET, Endpoint: /students/active. Không có params.
# 2. Output:
# - Chuỗi JSON gồm 2 trường: "message" (thông báo) và "data" (danh sách sinh viên).
# 3. Điều kiện lọc:
# - Trạng thái sinh viên: status == "active".

# 4. Các bước xử lý:
# - Bước 1: Tạo route GET /students/active.
# - Bước 2: Duyệt danh sách, lọc sinh viên có status "active" vào mảng mới.
# - Bước 3: Kiểm tra mảng mới. Nếu rỗng -> Trả về thông báo "Không có sinh viên..." và data = [].
# - Bước 4: Nếu có dữ liệu -> Trả về thông báo thành công và data là mảng vừa lọc.

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"},
]


@app.get("/students/active")
def get_active_students():
    active_students = [
        student for student in students if student.get("status") == "active"
    ]

    if not active_students:
        return {"message": "Không có sinh viên đang học", "data": []}

    return {"message": "Danh sách sinh viên đang học", "data": active_students}
