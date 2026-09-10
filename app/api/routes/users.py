# # app/api/routes/users.py

# from fastapi import APIRouter, HTTPException, Depends
# from sqlalchemy.orm import Session
# from typing import List

# # استيراد الـ Schemas
# from app.schemas.user import UserCreate, UserResponse

# # استيراد Model المستخدم
# from app.models.user import User

# # استيراد دالة الاتصال بقاعدة البيانات ودالة التشفير
# from app.api.dependencies import get_db,get_current_active_user
# from app.core.security import get_password_hash

# router = APIRouter()

# # داخل app/api/routes/users.py

# # تأكد من استيراد get_current_active_user في أعلى الملف:
# # from app.api.dependencies import get_db, get_current_active_user

# # ---------------------------------------------------------
# # 3. جلب بيانات المستخدم الحالي (Profile)
# # ---------------------------------------------------------
# @router.get("/me", response_model=UserResponse)
# def read_users_me(
#     # بوضع Depends هنا، FastAPI سيطلب الـ Token تلقائياً قبل تنفيذ الدالة
#     current_user: User = Depends(get_current_active_user)
# ):
#     """جلب بيانات المستخدم الذي قام بتسجيل الدخول حالياً"""
#     # لا نحتاج للبحث في قاعدة البيانات، فالحارس (Dependency) جلب المستخدم بالفعل!
#     return current_user


# # ---------------------------------------------------------
# # 1. إنشاء مستخدم جديد (التسجيل / Register)
# # ---------------------------------------------------------
# @router.post("/", response_model=UserResponse)
# def create_user(
#     user_in: UserCreate, 
#     db: Session = Depends(get_db)
# ):
#     """تسجيل مستخدم جديد مع تشفير كلمة المرور"""
    
#     # 1. التحقق مما إذا كان الإيميل موجوداً بالفعل في قاعدة البيانات
#     existing_user = db.query(User).filter(User.email == user_in.email).first()
#     if existing_user:
#         # إذا كان موجوداً، نرفض الطلب بخطأ 400 (Bad Request)
#         raise HTTPException(
#             status_code=400, 
#             detail="هذا البريد الإلكتروني مسجل بالفعل."
#         )
    
#     # 2. تشفير كلمة المرور
#     hashed_pwd = get_password_hash(user_in.password)
    
#     # 3. إنشاء كائن المستخدم الجديد
#     # نأخذ البيانات من user_in، ولكن نستبدل كلمة المرور العادية بالكلمة المشفرة
#     new_user = User(
#         email=user_in.email,
#         full_name=user_in.full_name,
#         password_hash=hashed_pwd, # هنا نضع الكلمة المشفرة
#         role=user_in.role
#     )
    
#     # 4. حفظ المستخدم في قاعدة البيانات
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
    
#     # سيتم إرجاع new_user، وبفضل UserResponse سيتم إخفاء كلمة المرور تلقائياً
#     return new_user

# # ---------------------------------------------------------
# # 2. جلب قائمة المستخدمين (للتأكد من العمل)
# # ---------------------------------------------------------
# @router.get("/", response_model=List[UserResponse])
# def get_users(
#     skip: int = 0, 
#     limit: int = 10, 
#     db: Session = Depends(get_db)
# ):
#     """جلب قائمة المستخدمين"""
#     users = db.query(User).offset(skip).limit(limit).all()
#     return users


# app/api/routes/users.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.schemas.user import UserCreate, UserResponse
from app.models.user import User
from app.api.dependencies import get_db, get_current_active_user
from app.services.user_service import UserService

router = APIRouter()

# ---------------------------------------------------------
# 1. جلب بيانات المستخدم الحالي (Profile)
# ---------------------------------------------------------
@router.get("/me", response_model=UserResponse)
def read_users_me(
    current_user: User = Depends(get_current_active_user)
):
    """جلب بيانات المستخدم الذي قام بتسجيل الدخول حالياً"""
    return current_user

# ---------------------------------------------------------
# 2. إنشاء مستخدم جديد (التسجيل / Register)
# ---------------------------------------------------------
@router.post("/", response_model=UserResponse)
def create_user(
    user_in: UserCreate, 
    db: Session = Depends(get_db)
):
    """تسجيل مستخدم جديد مع تشفير كلمة المرور (عبر طبقة الخدمات)"""
    return UserService.create(db, user_in)

# ---------------------------------------------------------
# 3. جلب قائمة المستخدمين
# ---------------------------------------------------------
@router.get("/", response_model=List[UserResponse])
def get_users(
    skip: int = 0, 
    limit: int = 10, 
    db: Session = Depends(get_db)
):
    """جلب قائمة المستخدمين (عبر طبقة الخدمات)"""
    return UserService.get_all(db, skip, limit)
