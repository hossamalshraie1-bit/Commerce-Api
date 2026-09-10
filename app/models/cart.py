# app/models/cart.py

from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base # تأكد من مسار الاستيراد الخاص بملف قاعدة البيانات لديك

class Cart(Base):
    __tablename__ = "carts"

    id = Column(Integer, primary_key=True, index=True)
    # كل مستخدم لديه سلة واحدة فقط (unique=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)

    # العلاقة مع العناصر (عند حذف السلة، تحذف العناصر بداخلها تلقائياً)
    items = relationship("CartItem", back_populates="cart", cascade="all, delete-orphan")
    user = relationship("User")

class CartItem(Base):
    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True, index=True)
    cart_id = Column(Integer, ForeignKey("carts.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, default=1)

    # العلاقات
    cart = relationship("Cart", back_populates="items")
    product = relationship("Product")
