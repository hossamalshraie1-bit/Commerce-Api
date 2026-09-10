# app/models/product.py

# استيراد أنواع البيانات من SQLAlchemy
from sqlalchemy import Column, Integer, String, Float, Boolean, Text
# استيراد الكلاس الأساسي الذي أنشأناه سابقاً
from app.db.base import Base

# كلاس المنتج يرث من Base ليعرف SQLAlchemy أنه جدول
class Product(Base):
    # اسم الجدول في قاعدة البيانات
    __tablename__ = "products"

    # تعريف الأعمدة (Columns)
    # primary_key=True تجعله المعرف الأساسي، index=True تسرّع عملية البحث عنه
    id = Column(Integer, primary_key=True, index=True)
    
    # اسم المنتج: نص، لا يمكن أن يكون فارغاً (nullable=False)، وسريع البحث (index=True)
    name = Column(String(100), index=True, nullable=False)
    
    # الوصف: يمكن أن يكون نصاً طويلاً، ويمكن أن يكون فارغاً (nullable=True)
    description = Column(Text, nullable=True)
    
    # السعر: رقم عشري، لا يمكن أن يكون فارغاً
    price = Column(Float, nullable=False)
    
    # القسم
    category = Column(String(50), nullable=False)
    
    # حالة المنتج (مفعل أم لا)، القيمة الافتراضية هي True
    is_active = Column(Boolean, default=True)

    # --- السطر الجديد الذي سنضيفه للمخزون ---
    quantity = Column(Integer, default=0) 

    image_url = Column(String(255), nullable=True)  # رابط الصورة، يمكن أن يكون فارغاً
