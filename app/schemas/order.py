# app/schemas/order.py

from pydantic import BaseModel, Field
from typing import List
from datetime import datetime

# 1. مخطط استقبال عنصر واحد داخل الطلب
class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0, description="الكمية المطلوبة يجب أن تكون أكبر من 0")

# 2. مخطط استقبال الطلب بالكامل (يحتوي على قائمة من العناصر)
class OrderCreate(BaseModel):
    items: List[OrderItemCreate]

# 3. مخطط إرجاع بيانات العنصر (يحتوي على السعر وقت الشراء)
class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    unit_price: float
    
    model_config = {"from_attributes": True}

# 4. مخطط إرجاع بيانات الطلب بالكامل للعميل
class OrderResponse(BaseModel):
    id: int
    user_id: int
    status: str
    total_price: float
    created_at: datetime
    items: List[OrderItemResponse] # جلب المنتجات المرتبطة تلقائياً بفضل العلاقات
    
    model_config = {"from_attributes": True}


# app/schemas/order.py (أضف هذه الكلاسات)

from typing import Literal

# حصر الحالات المسموحة لمنع الأخطاء الإملائية
class OrderStatusUpdate(BaseModel):
    status: Literal["PENDING", "PROCESSING", "SHIPPED", "DELIVERED", "CANCELLED"]

class InvoiceResponse(BaseModel):
    invoice_number: str
    date: str
    customer_id: int
    total_amount: float
    status: str
    items: list
