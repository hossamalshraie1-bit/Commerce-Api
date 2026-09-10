# app/api/routes/admin_users.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel

from app.api.dependencies import get_db, get_current_admin_user
from app.models.user import User
from app.schemas.user import UserResponse  # تأكد من وجود هذا المخطط لديك
from app.services.user_service import UserService

# حماية كاملة: هذا المسار لا يدخله سوى الإدمن
router = APIRouter(dependencies=[Depends(get_current_admin_user)])

# مخطط بسيط لاستقبال حالة الإيقاف/التفعيل
class UserStatusUpdate(BaseModel):
    is_active: bool

@router.get("/", response_model=List[UserResponse])
def get_all_users(
    skip: int = 0, 
    limit: int = 50, 
    db: Session = Depends(get_db)
):
    """جلب قائمة جميع المستخدمين للإدارة"""
    return UserService.get_all(db, skip=skip, limit=limit)

@router.patch("/{user_id}/status", response_model=UserResponse)
def update_user_status(
    user_id: int, 
    status_update: UserStatusUpdate, 
    db: Session = Depends(get_db)
):
    """
    إيقاف أو تفعيل حساب مستخدم: 
    إذا تم إرسال is_active: false، سيتم إيقاف المستخدم ولن يتمكن من الطلب.
    """
    return UserService.toggle_user_status(db, user_id, status_update.is_active)
