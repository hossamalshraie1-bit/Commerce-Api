# app/api/routes/admin_orders.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.api.dependencies import get_db, get_current_admin_user
from app.models.user import User
from app.schemas.order import OrderResponse, OrderStatusUpdate, InvoiceResponse
from app.services.order_service import OrderService

# هذا الـ Router محمي بالكامل بصلاحيات الإدمن فقط
router = APIRouter(dependencies=[Depends(get_current_admin_user)])

@router.get("/", response_model=List[OrderResponse])
def get_all_orders(
    skip: int = 0, 
    limit: int = 50, 
    db: Session = Depends(get_db)
):
    """جلب جميع الطلبات (للوحة تحكم الإدارة)"""
    return OrderService.get_all_orders_for_admin(db, skip, limit)

@router.patch("/{order_id}/status", response_model=OrderResponse)
def update_status(
    order_id: int, 
    status_update: OrderStatusUpdate, 
    db: Session = Depends(get_db)
):
    """تحديث حالة الطلب (قيد الانتظار، مشحون، مكتمل...)"""
    return OrderService.update_order_status(db, order_id, status_update.status)

@router.get("/{order_id}/invoice", response_model=InvoiceResponse)
def get_order_invoice(
    order_id: int, 
    db: Session = Depends(get_db)
):
    """إصدار الفاتورة الإلكترونية للطلب"""
    return OrderService.generate_electronic_invoice(db, order_id)
