# app/api/routes/auth.py

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.models.user import User
from app.core.security import verify_password, create_access_token
from app.schemas.auth import Token

router = APIRouter()

# ---------------------------------------------------------
# مسار تسجيل الدخول (Login)
# ---------------------------------------------------------
@router.post("/login", response_model=Token)
def login_for_access_token(
    # FastAPI يوفر كلاس جاهز اسمه OAuth2PasswordRequestForm
    # هذا الكلاس يتوقع دائماً حقلي: username و password
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    تسجيل الدخول للحصول على JWT Token.
    ملاحظة: سنستخدم حقل الـ username لإرسال الإيميل.
    """
    
    # 1. البحث عن المستخدم في قاعدة البيانات بواسطة الإيميل (الموجود في حقل username)
    user = db.query(User).filter(User.email == form_data.username).first()
    
    # 2. التحقق من وجود المستخدم، ومن صحة كلمة المرور
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="البريد الإلكتروني أو كلمة المرور غير صحيحة",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 3. إذا كانت البيانات صحيحة، ننشئ الـ Token
    # المتغير 'sub' (Subject) هو معيار متفق عليه في JWT لوضع المعرف الرئيسي للمستخدم
    access_token = create_access_token(data={"sub": user.email})
    
    # 4. إرجاع الـ Token للمستخدم
    return {"access_token": access_token, "token_type": "bearer"}
