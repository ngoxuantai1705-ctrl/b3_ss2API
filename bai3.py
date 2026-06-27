from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

'''
Câu 1: Input của bài toán là gì?
- Danh sách students gồm các thông tin: id, name, status

Câu 2: Output mong muốn là gì?
 API trả về danh sách các sinh viên có status = "active".
 Nếu không có sinh viên nào đang học thì trả về:
{
    "message": "Không có sinh viên đang học",
    "data": []
}

Câu 3: Điều kiện xác định sinh viên đang học là gì?
status == "active"

Câu 4: Các bước xử lý API GET /students/active
Bước 1: Nhận request GET /students/active.
Bước 2: Duyệt qua danh sách students.
Bước 3: Lọc các sinh viên có status = "active".
Bước 4: Nếu danh sách rỗng thì trả về:
Không có sinh viên đang học.
 Ngược lại trả về danh sách sinh viên đang học.
'''

@app.get("/students/active")
def get_active_students():

    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }
