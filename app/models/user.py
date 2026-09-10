# app/models/user.py

from sqlalchemy import Column, Integer, String, Boolean
from app.db.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    
    # الإيميل يجب أن يكون فريداً (unique=True) فلا يمكن لمستخدمين التسجيل بنفس الإيميل
    email = Column(String(100), unique=True, index=True, nullable=False)
    
    # اسم المستخدم
    full_name = Column(String(100), nullable=True)
    
    # هنا نحفظ الكلمة المشفرة فقط
    password_hash = Column(String(255), nullable=False)
    
    # حالة الحساب (يمكن للإدمن إيقاف حساب بتغيير هذه القيمة)
    is_active = Column(Boolean, default=True)
    
    # دور المستخدم (سنستخدمها لاحقاً في الصلاحيات: ADMIN, CUSTOMER, MANAGER)
    role = Column(String(50), default="CUSTOMER")
