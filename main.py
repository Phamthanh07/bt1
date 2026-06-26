"""
(1) Phân tích lỗi
Luồng xử lý hiện tại: Khi gọi GET /getStudents, hàm get_students() trả về một chuỗi string "Danh sach sinh vien: [...]". FastAPI sẽ gửi chuỗi này về client dưới dạng plain text, không phải JSON.

Nguyên nhân frontend không đọc được: Frontend thường mong đợi dữ liệu dạng JSON (ví dụ ["An","Binh","Cuong"]). Khi API trả về string, frontend không thể parse thành danh sách để hiển thị.

Lỗi thiết kế REST endpoint:

Tên route /getStudents mang phong cách RPC (giống gọi hàm), không tuân thủ RESTful.

Theo chuẩn REST, endpoint cho danh sách nên là danh từ số nhiều → /students.

(2) Sửa lỗi
Đổi endpoint sang chuẩn RESTful: dùng /students thay vì /getStudents.

Trả về JSON array đúng chuẩn: trả trực tiếp danh sách students thay vì nối chuỗi.

Không dùng string concat: để FastAPI tự động chuyển Python list/dict thành JSON.

Ví dụ code sửa:
"""

from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]


@app.get("/students")
def get_students():
    """Lấy"""
    return students
