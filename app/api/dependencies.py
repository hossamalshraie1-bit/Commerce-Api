# app/api/dependencies.py

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import jwt
from jwt.exceptions import InvalidTokenError

from app.db.session import SessionLocal
from app.core.config import settings
from app.core.security import ALGORITHM
from app.models.user import User
from app.schemas.auth import TokenData

# إعداد OAuth2: هذا السطر يخبر FastAPI بالرابط الذي يعطي الـ Token
# بفضله سيظهر زر القفل (Authorize) في أعلى واجهة Swagger
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

def get_db():
    """حقن جلسة قاعدة البيانات"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(
    token: str = Depends(oauth2_scheme), 
    db: Session = Depends(get_db)
):
    """
    هذه الدالة تفك تشفير الـ Token، تبحث عن المستخدم، وترجعه.
    إذا كان الـ Token مزيفاً أو منتهياً، سترفض الطلب.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="تعذر التحقق من بيانات الاعتماد (Token غير صالح أو منتهي)",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # فك تشفير الـ Token باستخدام المفتاح السري
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        # استخراج الإيميل (الذي خزنناه تحت اسم 'sub')
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
        token_data = TokenData(email=email)
    except InvalidTokenError:
        raise credentials_exception
        
    # البحث عن المستخدم في قاعدة البيانات
    user = db.query(User).filter(User.email == token_data.email).first()
    if user is None:
        raise credentials_exception
        
    return user

def get_current_active_user(current_user: User = Depends(get_current_user)):
    """التحقق مما إذا كان حساب المستخدم مفعلاً (وليس محظوراً)"""
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="هذا الحساب غير مفعل")
    return current_user

def get_current_admin_user(current_user: User = Depends(get_current_active_user)):
    """حارس خاص: يسمح بالمرور فقط للمستخدمين من نوع ADMIN"""
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="عذراً، لا تمتلك صلاحيات مدير لإجراء هذه العملية"
        )
    return current_user
