# app/schemas/user.py

from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# المخطط الأساسي
class UserBase(BaseModel):
    # استخدام EmailStr للتحقق تلقائياً من صيغة الإيميل (يتطلب تثبيت email-validator لاحقاً إذا لزم الأمر، أو نكتفي بـ str حالياً)
    email: str
    full_name: Optional[str] = None
    is_active: bool = True
    role: str = "CUSTOMER"

# مخطط الإنشاء (يحتوي على كلمة المرور الأصلية)
class UserCreate(UserBase):
    password: str = Field(..., min_length=6, description="كلمة المرور يجب ألا تقل عن 6 أحرف")

# مخطط الإرجاع (لا يحتوي على كلمة المرور!)
class UserResponse(UserBase):
    id: int

    model_config = {"from_attributes": True}
