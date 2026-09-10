# app/repositories/order_repository.py

from sqlalchemy.orm import Session
from app.models.order import Order, OrderItem

class OrderRepository:
    
    @staticmethod
    def create(db: Session, order: Order, items: list[OrderItem]) -> Order:
        """حفظ الطلب وعناصره في قاعدة البيانات دفعة واحدة"""
        
        # 1. حفظ الطلب أولاً للحصول على الـ ID الخاص به
        db.add(order)
        db.flush() 
        
        # 2. ربط العناصر برقم الطلب الجديد وإضافتها
        for item in items:
            item.order_id = order.id
            db.add(item)
            
        # 3. تأكيد الحفظ (سيقوم أيضاً بحفظ التعديلات التي طرأت على كمية المنتجات)
        db.commit()
        db.refresh(order)
        
        return order


    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 50):
        """جلب جميع الطلبات للمدير (مرتبة من الأحدث للأقدم)"""
        return db.query(Order).order_by(Order.id.desc()).offset(skip).limit(limit).all()

    @staticmethod
    def get_by_id(db: Session, order_id: int) -> Order | None:
        """جلب طلب محدد"""
        return db.query(Order).filter(Order.id == order_id).first()

    @staticmethod
    def update(db: Session, order: Order) -> Order:
        """حفظ التعديلات على الطلب (مثل تغيير الحالة)"""
        db.commit()
        db.refresh(order)
        return order

    @staticmethod
    def get_by_id_and_user(db: Session, order_id: int, user_id: int) -> Order | None:
        """جلب الطلب بناءً على رقم الطلب ورقم المستخدم (للأمان)"""
        return db.query(Order).filter(Order.id == order_id, Order.user_id == user_id).first()
