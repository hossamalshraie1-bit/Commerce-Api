# app/core/security.py

from passlib.context import CryptContext

# أضف هذه الاستيرادات في بداية الملف:
import jwt
from datetime import datetime, timedelta, timezone
from app.core.config import settings

# إعداد Passlib لاستخدام خوارزمية bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    """تأخذ كلمة المرور العادية وترجع النص المشفر"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """تقارن بين كلمة المرور المدخلة أثناء تسجيل الدخول وبين الكلمة المشفرة في قاعدة البيانات"""
    return pwd_context.verify(plain_password, hashed_password)




# الخوارزمية المستخدمة لإنشاء الـ Token
ALGORITHM = "HS256"

# -- (دوال get_password_hash و verify_password تبقى كما هي) --

def create_access_token(data: dict):
    """تقوم بإنشاء JWT Token يحتوي على بيانات المستخدم وتاريخ الانتهاء"""
    # نأخذ نسخة من البيانات (عادة نضع فيها إيميل المستخدم)
    to_encode = data.copy()
    
    # تحديد وقت انتهاء صلاحية الـ Token (مثلاً بعد 30 دقيقة)
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # إضافة وقت الانتهاء إلى البيانات
    to_encode.update({"exp": expire})
    
    # تشفير البيانات وإنشاء الـ Token باستخدام المفتاح السري
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    
    return encoded_jwt
