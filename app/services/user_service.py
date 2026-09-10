# app/services/user_service.py

from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import get_password_hash
# استيراد مستودع المستخدمين الجديد
from app.repositories.user_repository import UserRepository 

class UserService:
    
    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 10):
        """جلب قائمة المستخدمين عبر المستودع"""
        return UserRepository.get_all(db, skip, limit)

    @staticmethod
    def create(db: Session, user_in: UserCreate):
        """إنشاء مستخدم جديد مع التحقق والتشفير"""
        
        # 1. التحقق مما إذا كان الإيميل موجوداً بالفعل عبر المستودع
        existing_user = UserRepository.get_by_email(db, user_in.email)
        if existing_user:
            raise HTTPException(
                status_code=400, 
                detail="هذا البريد الإلكتروني مسجل بالفعل."
            )
        
        # 2. تشفير كلمة المرور (Business Logic)
        hashed_pwd = get_password_hash(user_in.password)
        
        # 3. بناء كائن المستخدم الجديد
        new_user = User(
            email=user_in.email,
            full_name=user_in.full_name,
            password_hash=hashed_pwd,
            role=user_in.role
        )
        
        # 4. إرسال الكائن الجاهز للمستودع لحفظه
        return UserRepository.create(db, new_user)


    # app/services/user_service.py

# ... (الكود السابق) ...

    @staticmethod
    def toggle_user_status(db: Session, user_id: int, is_active: bool) -> User:
        """تغيير حالة حساب المستخدم (إيقاف / تفعيل) من قبل الإدارة"""
        user = UserRepository.get_by_id(db, user_id)
        
        if not user:
            raise HTTPException(status_code=404, detail="المستخدم غير موجود")
            
        # لا تسمح للإدمن بإيقاف حسابه الشخصي بالخطأ
        if user.role == "ADMIN":
            raise HTTPException(status_code=400, detail="لا يمكن إيقاف حساب مدير نظام آخر من هنا")
            
        user.is_active = is_active
        return UserRepository.update(db, user)

