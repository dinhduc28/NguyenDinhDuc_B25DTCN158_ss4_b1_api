"""
Phần 1: Phân tích lỗi

Câu 1: Khi gọi GET /products/1, vì sao API trả về 404 Not Found?
Trả lời: Vì route được khai báo sai là /products/product_id, nên FastAPI hiểu product_id là chuỗi cố định chứ không phải Path Parameter. Do đó khi truy cập /products/1 sẽ không khớp với route và trả về lỗi 404.

Câu 2: Dòng code nào đang khai báo sai Path Parameter?
Trả lời: Dòng:

@app.get("/products/product_id")

Câu 3: Vì sao /products/product_id không phải là Path Parameter?
Trả lời: Vì product_id không được đặt trong dấu ngoặc nhọn {}, nên FastAPI coi đây là một phần cố định của URL.

Câu 4: Endpoint đúng cần sửa thành gì?
Trả lời: Endpoint đúng là:

@app.get("/products/{product_id}")
"""

from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return {
                "message": "Lấy thông tin sản phẩm thành công",
                "data": product
            }

    return {
        "message": "Không tìm thấy sản phẩm"
    }