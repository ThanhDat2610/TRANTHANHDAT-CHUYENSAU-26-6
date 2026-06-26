from fastapi import FastAPI

# Khởi tạo ứng dụng FastAPI
app = FastAPI()

# Dữ liệu mẫu
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def get_active_students():
    """
    API lấy danh sách sinh viên đang học.
    Điều kiện: status == "active"
    """

    active_students = []

    # Duyệt danh sách và lọc sinh viên đang học
    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    # Trường hợp không có sinh viên đang học
    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    # Trả về danh sách sinh viên đang học
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }