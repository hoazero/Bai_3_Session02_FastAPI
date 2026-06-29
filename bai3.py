# 1. Input:
# Danh sách sinh viên có sẵn trong hệ thống (biến students chứa thông tin về id, name, và status).
 
# 2.Output:
# Một object JSON chứa hai thông tin: message (chuỗi thông báo trạng thái) và data (mảng chứa
# danh sách các sinh viên lọc được hoặc mảng rỗng nếu không có ai).

# 3.Điều kiện nào dùng để xác định sinh viên đang học?
# Sinh viên có trường dữ liệu status == "active".

# 4. Các bước xử lý API GET /students/active:
# Bước 1: Khai báo một danh sách rỗng (ví dụ: active_students = []) để lưu kết quả lọc.
# Bước 2: Duyệt qua từng sinh viên trong danh sách dữ liệu gốc students.
# Bước 3: Kiểm tra nếu thuộc tính status của sinh viên đó bằng "active", tiến hành thêm sinh viên này vào danh sách active_students.
# Bước 4: Kiểm tra danh sách active_students sau khi lọc:
# Nếu danh sách rỗng (độ dài bằng 0), trả về response với message: "Không có sinh viên đang học" và data: [].
# Nếu danh sách có phần tử, trả về response với message: "Danh sách sinh viên đang học" và data: active_students.

# Code hoàn chỉnh

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")

def get_active_students():
    active_students = [s for s in students if s["status"] == "active"]

    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }