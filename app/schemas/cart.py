# app/schemas/cart.py

from pydantic import BaseModel
from typing import List
from app.schemas.product import ProductResponse

# 1. المخطط المستخدم عند قيام العميل بإضافة منتج للسلة
class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = 1

# 2. المخطط المستخدم لعرض عنصر واحد داخل السلة
class CartItemResponse(BaseModel):
    id: int
    quantity: int
    product: ProductResponse # جلب تفاصيل المنتج بالكامل (الاسم، السعر، الصورة)

    class Config:
        from_attributes = True

# 3. المخطط المستخدم لعرض السلة بالكامل للعميل
class CartResponse(BaseModel):
    id: int
    user_id: int
    items: List[CartItemResponse] = []
    
    # سنقوم بحساب هذا الحقل برمجياً في طبقة الـ Service
    total_price: float = 0.0 

    class Config:
        from_attributes = True
