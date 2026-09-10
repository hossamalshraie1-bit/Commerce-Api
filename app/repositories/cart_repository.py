# app/repositories/cart_repository.py

from sqlalchemy.orm import Session
from app.models.cart import Cart, CartItem

class CartRepository:
    
    @staticmethod
    def get_cart_by_user_id(db: Session, user_id: int) -> Cart | None:
        """جلب سلة المستخدم"""
        return db.query(Cart).filter(Cart.user_id == user_id).first()

    @staticmethod
    def create_cart(db: Session, user_id: int) -> Cart:
        """إنشاء سلة جديدة للمستخدم"""
        new_cart = Cart(user_id=user_id)
        db.add(new_cart)
        db.commit()
        db.refresh(new_cart)
        return new_cart

    @staticmethod
    def get_cart_item(db: Session, cart_id: int, product_id: int) -> CartItem | None:
        """البحث عما إذا كان المنتج موجوداً مسبقاً داخل السلة"""
        return db.query(CartItem).filter(
            CartItem.cart_id == cart_id, 
            CartItem.product_id == product_id
        ).first()

    @staticmethod
    def get_cart_item_by_id(db: Session, item_id: int) -> CartItem | None:
        """جلب عنصر من السلة بواسطة الـ ID الخاص به (يفيد عند الحذف)"""
        return db.query(CartItem).filter(CartItem.id == item_id).first()

    @staticmethod
    def add_item(db: Session, item: CartItem) -> CartItem:
        """إضافة عنصر جديد للسلة"""
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    @staticmethod
    def update_item(db: Session, item: CartItem) -> CartItem:
        """حفظ التعديلات على عنصر في السلة (مثل زيادة الكمية)"""
        db.commit()
        db.refresh(item)
        return item

    @staticmethod
    def delete_item(db: Session, item: CartItem) -> None:
        """حذف عنصر من السلة"""
        db.delete(item)
        db.commit()


    @staticmethod
    def clear_cart(db: Session, cart_id: int) -> None:
        """حذف جميع العناصر من السلة (تفريغ السلة بعد إتمام الطلب)"""
        db.query(CartItem).filter(CartItem.cart_id == cart_id).delete()
        db.commit()