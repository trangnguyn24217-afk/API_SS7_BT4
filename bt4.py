from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]

# Tối ưu cấu trúc: chuyển List 
orders_dict = {o["id"]: o for o in orders_list}


@app.get("/orders/{order_id}/payment")
def get_payment_info(order_id: int):
    try:
        # Bẫy 1: order_id không tồn tại
        order = orders_dict.get(order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")

        # Vùng logic có khả năng phát sinh lỗi hệ thống (ép kiểu, tính toán...)
        payment_info = {
            "id": order["id"],
            "code": order["code"],
            "payment_status": order["payment_status"],
            "method": order["method"]
        }
        return payment_info

    except HTTPException:
        # Cho phép lỗi nghiệp vụ chủ động (404, 400...) đi qua nguyên vẹn
        raise
    except Exception:
        # Bẫy 2: chặn đứng mọi lỗi hệ thống thô, không lộ stack trace
        raise HTTPException(
            status_code=500,
            detail="Đã có lỗi xảy ra, vui lòng thử lại sau"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)