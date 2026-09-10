# app/api/routes/cart.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, get_current_active_user
from app.models.user import User
from app.schemas.cart import CartResponse, CartItemCreate
from app.services.cart_service import CartService

router = APIRouter()

@router.get("/", response_model=CartResponse)
def get_user_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """جلب محتويات السلة الخاصة بالمستخدم الحالي"""
    return CartService.get_cart(db, current_user.id)

@router.post("/items", response_model=CartResponse)
def add_item_to_cart(
    item_in: CartItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """إضافة منتج إلى سلة المستخدم"""
    return CartService.add_item_to_cart(db, current_user.id, item_in)

@router.delete("/items/{item_id}", response_model=CartResponse)
def remove_item_from_cart(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """حذف منتج معين من السلة"""
    return CartService.remove_item(db, current_user.id, item_id)
