# app/models/order.py

from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.db.base import Base

# 1. جدول الطلبات الأساسي
class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    
    # ربط الطلب بالعميل الذي قام بشرائه (علاقة ForeignKey)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # حالة الطلب (PENDING, CONFIRMED, SHIPPED, DELIVERED, CANCELLED)
    status = Column(String(50), default="PENDING")
    
    # إجمالي السعر
    total_price = Column(Float, default=0.0)
    
    # تاريخ إنشاء الطلب (يأخذ الوقت الحالي تلقائياً)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # بناء العلاقة العكسية مع المستخدم وتفاصيل الطلب
    user = relationship("User")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")

# 2. جدول تفاصيل الطلب (المنتجات داخل الطلب)
class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    
    # ربط العنصر بالطلب الأساسي
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    
    # ربط العنصر بالمنتج
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    
    # الكمية المطلوبة من هذا المنتج
    quantity = Column(Integer, nullable=False)
    
    # سعر الوحدة وقت الشراء (مهم جداً حفظه هنا لأن سعر المنتج الأصلي قد يتغير مستقبلاً)
    unit_price = Column(Float, nullable=False)

    # بناء العلاقات
    order = relationship("Order", back_populates="items")
    product = relationship("Product")
