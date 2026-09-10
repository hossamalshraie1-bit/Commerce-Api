# app/api/routes/analytics.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.api.dependencies import get_db, get_current_admin_user
from app.models.order import Order
from app.models.product import Product
from app.models.user import User

router = APIRouter()

@router.get("/dashboard")
def get_admin_dashboard(
    db: Session = Depends(get_db),
    # حماية المسار: للإدمن فقط
    current_user: User = Depends(get_current_admin_user)
):
    """جلب إحصائيات المتجر للوحة تحكم الإدارة"""
    
    # 1. حساب إجمالي الإيرادات (مجموع حقل total_price في كل الطلبات)
    # استخدام scalar() يرجع القيمة مباشرة كرقم بدلاً من صفوف
    total_revenue = db.query(func.sum(Order.total_price)).scalar() or 0.0
    
    # 2. حساب إجمالي عدد الطلبات
    total_orders = db.query(func.count(Order.id)).scalar() or 0
    
    # 3. حساب عدد المستخدمين المسجلين
    total_users = db.query(func.count(User.id)).scalar() or 0
    
    # 4. تنبيهات المخزون: جلب المنتجات التي كميتها أقل من 5
    low_stock_products = db.query(Product).filter(Product.quantity < 5).all()
    
    return {
        "metrics": {
            "total_revenue": total_revenue,
            "total_orders": total_orders,
            "total_users": total_users
        },
        "alerts": {
            "low_stock_count": len(low_stock_products),
            "low_stock_items": [{"id": p.id, "name": p.name, "quantity": p.quantity} for p in low_stock_products]
        }
    }
