from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():
    return students


    """
    Câu 1. Endpoint hiện tại trong source code là gì?

Endpoint hiện tại là:

@app.get("/student")

Khi gửi yêu cầu:

GET /student

FastAPI sẽ gọi hàm:

def get_student():
    return students[0]
Câu 2. Vì sao khi gọi GET /students bị lỗi 404 Not Found?

Vì trong source code chỉ khai báo endpoint:

@app.get("/student")

Trong khi tester gọi:

GET /students

Hai đường dẫn này khác nhau (/student và /students). FastAPI yêu cầu URL phải khớp hoàn toàn với endpoint đã khai báo nên khi gọi /students sẽ trả về lỗi 404 Not Found.

Câu 3. Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?

Theo yêu cầu của khách hàng, API này dùng để lấy toàn bộ danh sách sinh viên.

/student thường biểu thị một sinh viên.
/students biểu thị danh sách nhiều sinh viên.

Do đó, endpoint /student chưa đúng với ý nghĩa nghiệp vụ và không đúng theo yêu cầu của khách hàng.

Câu 4. Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?

Dòng lệnh:

return students[0]

chỉ trả về phần tử đầu tiên của danh sách sinh viên:

{"id": 1, "name": "An"}

Trong khi yêu cầu của khách hàng là API phải trả về toàn bộ danh sách sinh viên, vì vậy cần trả về biến students thay vì students[0].

Câu 5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?

API đúng là:

GET /students
    """