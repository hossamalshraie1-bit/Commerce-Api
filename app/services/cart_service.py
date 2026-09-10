# app/services/cart_service.py

from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.cart import CartItem
from app.schemas.cart import CartItemCreate

# استيراد المستودعات
from app.repositories.cart_repository import CartRepository
from app.repositories.product_repository import ProductRepository

class CartService:
    
    @staticmethod
    def get_or_create_cart(db: Session, user_id: int):
        """التحقق من وجود سلة للمستخدم، وإن لم توجد يتم إنشاؤها تلقائياً"""
        cart = CartRepository.get_cart_by_user_id(db, user_id)
        if not cart:
            cart = CartRepository.create_cart(db, user_id)
        return cart

    @staticmethod
    def get_cart(db: Session, user_id: int) -> dict:
        """جلب السلة مع حساب الإجمالي (لإرسالها للـ Router)"""
        cart = CartService.get_or_create_cart(db, user_id)
        
        # حساب السعر الإجمالي لجميع العناصر في السلة
        total_price = sum(item.quantity * item.product.price for item in cart.items)
        
        # بناء القاموس ليتوافق تماماً مع Schema الخاصة بـ CartResponse
        return {
            "id": cart.id,
            "user_id": cart.user_id,
            "items": cart.items,
            "total_price": total_price
        }

    @staticmethod
    def add_item_to_cart(db: Session, user_id: int, item_in: CartItemCreate):
        """منطق إضافة منتج للسلة"""
        cart = CartService.get_or_create_cart(db, user_id)
        
        # 1. التأكد أن المنتج موجود ونشط
        product = ProductRepository.get_by_id(db, item_in.product_id)
        if not product or not product.is_active:
            raise HTTPException(status_code=404, detail="المنتج غير موجود أو غير متاح حالياً")
        
        # 2. التأكد من توفر الكمية المطلوبة في المخزون
        if product.quantity < item_in.quantity:
            raise HTTPException(status_code=400, detail="الكمية المطلوبة غير متوفرة في المخزون")

        # 3. التأكد ما إذا كان المنتج موجوداً أصلاً في السلة
        existing_item = CartRepository.get_cart_item(db, cart.id, item_in.product_id)
        
        if existing_item:
            # إذا كان موجوداً، نزيد الكمية
            new_quantity = existing_item.quantity + item_in.quantity
            # التحقق مرة أخرى أن الكمية الإجمالية الجديدة لا تتجاوز المخزون
            if product.quantity < new_quantity:
                raise HTTPException(status_code=400, detail="إجمالي الكمية المطلوبة يتجاوز المخزون المتوفر")
            
            existing_item.quantity = new_quantity
            CartRepository.update_item(db, existing_item)
        else:
            # إذا لم يكن موجوداً، نضيفه كعنصر جديد
            new_item = CartItem(cart_id=cart.id, product_id=item_in.product_id, quantity=item_in.quantity)
            CartRepository.add_item(db, new_item)
            
        # إرجاع السلة المحدثة بعد الإضافة
        return CartService.get_cart(db, user_id)
        
    @staticmethod
    def remove_item(db: Session, user_id: int, item_id: int):
        """حذف منتج من السلة"""
        cart = CartService.get_or_create_cart(db, user_id)
        item = CartRepository.get_cart_item_by_id(db, item_id)
        
        # التأكد أن العنصر موجود وأنه يتبع فعلاً لسلة هذا المستخدم
        if not item or item.cart_id != cart.id:
            raise HTTPException(status_code=404, detail="العنصر غير موجود في سلتك")
            
        CartRepository.delete_item(db, item)
        return CartService.get_cart(db, user_id)
