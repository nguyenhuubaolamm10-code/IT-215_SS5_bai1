from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Laptop Dell", "price": 15000000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse Logitech", "price": 350000, "stock": 50},
]

_existing_codes = {item["code"] for item in products}


class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int


def _next_product_id() -> int:
    return max((item["id"] for item in products), default=0) + 1


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate):
    if payload.code in _existing_codes:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Mã sản phẩm '{payload.code}' đã tồn tại, vui lòng chọn mã khác.",
        )

    record = {
        "id": _next_product_id(),
        "code": payload.code,
        "name": payload.name,
        "price": payload.price,
        "stock": payload.stock,
    }

    products.append(record)
    _existing_codes.add(payload.code)

    return {
        "message": "Create product successfully",
        "data": record
    }