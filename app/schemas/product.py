# app/schemas/product.py

# استيراد BaseModel الذي تبنى عليه كل الـ Schemas، و Field لإضافة شروط دقيقة
from pydantic import BaseModel, Field
# استيراد Optional للسماح بوجود حقول اختيارية
from typing import Optional

# 1. المخطط الأساسي (Base Schema)
# يحتوي على الحقول المشتركة التي تتكرر دائماً
class ProductBase(BaseModel):
    # اسم المنتج: إجباري، لا يقل عن 3 أحرف، ولا يزيد عن 100
    name: str = Field(..., min_length=3, max_length=100, description="اسم المنتج")
    
    # وصف المنتج: اختياري (يمكن أن يكون None)، وقيمته الافتراضية None
    description: Optional[str] = None
    
    # السعر: إجباري، ويجب أن يكون أكبر من (gt) الصفر
    price: float = Field(..., gt=0, description="سعر المنتج، يجب أن يكون أكبر من 0")
    
    category: str
    is_active: bool = True

    # --- السطر الجديد ---
    quantity: int = Field(0, ge=0, description="الكمية المتوفرة في المخزون")

    image_url: Optional[str] = Field(None, description="رابط الصورة للمنتج، يمكن أن يكون فارغاً")

# 2. المخطط الخاص بإنشاء منتج (Create Schema)
# يرث كل شيء من ProductBase، ولا نحتاج لإضافة شيء جديد حالياً
# نفصله من الآن لسهولة التعديل مستقبلاً (مثلاً لو أردنا جعل بعض الحقول إجبارية عند الإنشاء فقط)
class ProductCreate(ProductBase):
    pass

# 3. المخطط الخاص بإرجاع البيانات للمستخدم (Response Schema)
# يرث كل شيء من ProductBase، ونضيف عليه الحقول التي تولدها قاعدة البيانات
class ProductResponse(ProductBase):
    id: int
    
    # هذا الإعداد ضروري جداً للمراحل القادمة
    # يخبر Pydantic أن يقرأ البيانات حتى لو كانت كائنات (Objects) قادمة من SQLAlchemy 
    # وليس فقط قواميس (Dictionaries)
    model_config = {"from_attributes": True}


# أضف هذا الكلاس في نهاية ملف app/schemas/product.py

class ProductUpdate(BaseModel):
    # جميع الحقول هنا اختيارية (Optional) لأن المستخدم قد يحدث حقلاً واحداً فقط
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    category: Optional[str] = None
    is_active: Optional[bool] = None
    quantity: Optional[int] = Field(None, ge=0)
