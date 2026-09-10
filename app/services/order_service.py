# app/services/order_service.py

from sqlalchemy.orm import Session
from fastapi import HTTPException, BackgroundTasks

from app.models.order import Order, OrderItem
from app.schemas.order import OrderCreate
from app.core.notifications import send_order_confirmation_email

# استيراد المستودعات
from app.repositories.order_repository import OrderRepository
from app.repositories.product_repository import ProductRepository

from app.repositories.cart_repository import CartRepository  # <--- استيراد مستودع السلة

class OrderService:
    @staticmethod
    def create_order(
        db: Session, 
        order_in: OrderCreate, 
        user_id: int, 
        user_email: str, 
        bg_tasks: BackgroundTasks
    ) -> Order:
        
        if not order_in.items:
            raise HTTPException(status_code=400, detail="الطلب فارغ")

        total_price = 0.0
        # تجهيز كائن الطلب المبدئي
        new_order = Order(user_id=user_id, status="PENDING", total_price=0.0)
        
        # قائمة لتجميع العناصر قبل إرسالها للمستودع
        order_items_to_create = []

        for item in order_in.items:
            # استخدام مستودع المنتجات بدلاً من استعلام قاعدة البيانات المباشر
            product = ProductRepository.get_by_id(db, item.product_id)
            
            if not product or not product.is_active or product.quantity < item.quantity:
                raise HTTPException(status_code=400, detail=f"المنتج {item.product_id} غير متاح أو الكمية لا تكفي")
                
            # خصم الكمية حسابياً (Business Logic)
            product.quantity -= item.quantity
            item_total = product.price * item.quantity
            total_price += item_total
            
            # تجهيز العنصر (بدون order_id لأن المستودع سيتكفل بإضافته)
            new_item = OrderItem(
                product_id=product.id, 
                quantity=item.quantity, 
                unit_price=product.price
            )
            order_items_to_create.append(new_item)

        new_order.total_price = total_price
        
        # 👈 إرسال الكائنات الجاهزة للمستودع ليقوم بحفظها كمعاملة واحدة
        created_order = OrderRepository.create(db, order=new_order, items=order_items_to_create)
        
        # إرسال الإيميل في الخلفية
        bg_tasks.add_task(
            send_order_confirmation_email, 
            email=user_email, 
            order_id=created_order.id, 
            total_price=created_order.total_price
        )
        
        return created_order


    @staticmethod
    def checkout_cart(
        db: Session, 
        user_id: int, 
        user_email: str, 
        bg_tasks: BackgroundTasks
    ) -> Order:
        """تحويل محتويات السلة إلى طلب نهائي وتفريغ السلة"""
        
        # 1. جلب سلة المستخدم
        cart = CartRepository.get_cart_by_user_id(db, user_id)
        if not cart or not cart.items:
            raise HTTPException(status_code=400, detail="السلة فارغة، لا يمكن إتمام الطلب")

        total_price = 0.0
        new_order = Order(user_id=user_id, status="PENDING", total_price=0.0)
        order_items_to_create = []

        # 2. المرور على عناصر السلة لتحويلها إلى عناصر طلب (Order Items)
        for item in cart.items:
            product = ProductRepository.get_by_id(db, item.product_id)
            
            # التأكد من التوفر وقت الدفع (لأنه ربما نفدت الكمية أثناء وجودها في السلة)
            if not product or not product.is_active or product.quantity < item.quantity:
                raise HTTPException(
                    status_code=400, 
                    detail=f"المنتج '{product.name if product else item.product_id}' غير متوفر بالكمية المطلوبة حالياً"
                )
            
            # خصم الكمية من المخزون الفعلي
            product.quantity -= item.quantity
            
            # حساب الإجمالي
            item_total = product.price * item.quantity
            total_price += item_total
            
            # إنشاء عنصر الطلب
            new_item = OrderItem(
                product_id=product.id,
                quantity=item.quantity,
                unit_price=product.price
            )
            order_items_to_create.append(new_item)

        new_order.total_price = total_price
        
        # 3. حفظ الطلب في قاعدة البيانات (حفظ Order و OrderItems معاً)
        created_order = OrderRepository.create(db, order=new_order, items=order_items_to_create)

        # 4. تفريغ السلة بعد أن تم إنشاء الطلب بنجاح!
        CartRepository.clear_cart(db, cart.id)

        # 5. إرسال إيميل التأكيد في الخلفية
        bg_tasks.add_task(
            send_order_confirmation_email, 
            email=user_email, 
            order_id=created_order.id, 
            total_price=created_order.total_price
        )

        return created_order


    @staticmethod
    def get_all_orders_for_admin(db: Session, skip: int = 0, limit: int = 50):
        """خدمة جلب جميع الطلبات للوحة التحكم"""
        return OrderRepository.get_all(db, skip, limit)

    @staticmethod
    def update_order_status(db: Session, order_id: int, status_update: str) -> Order:
        """تحديث حالة الطلب من قبل الإدارة"""
        order = OrderRepository.get_by_id(db, order_id)
        if not order:
            raise HTTPException(status_code=404, detail="الطلب غير موجود")
        
        # لا تسمح بتغيير حالة طلب ملغي مسبقاً
        if order.status == "CANCELLED":
            raise HTTPException(status_code=400, detail="لا يمكن تغيير حالة طلب تم إلغاؤه")
            
        order.status = status_update
        return OrderRepository.update(db, order)

    @staticmethod
    def generate_electronic_invoice(db: Session, order_id: int) -> dict:
        """توليد الفاتورة الإلكترونية للطلب"""
        order = OrderRepository.get_by_id(db, order_id)
        if not order:
            raise HTTPException(status_code=404, detail="الطلب غير موجود")
        
        # بناء هيكل الفاتورة (يمكن لاحقاً تصديره كـ PDF باستخدام مكتبات مثل ReportLab)
        invoice_data = {
            "invoice_number": f"INV-{order.id}-100{order.user_id}",
            # نفترض وجود حقل created_at، وإلا نستخدم نص ثابت مؤقتاً
            "date": str(getattr(order, 'created_at', 'تاريخ غير محدد')), 
            "customer_id": order.user_id,
            "status": order.status,
            "total_amount": order.total_price,
            "items": [
                {
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "unit_price": item.unit_price,
                    "total": item.quantity * item.unit_price
                } for item in order.items
            ]
        }
        return invoice_data


    # داخل app/services/order_service.py

    @staticmethod
    def cancel_user_order(db: Session, order_id: int, user_id: int) -> Order:
        """إلغاء الطلب من قبل العميل وإرجاع الكميات للمخزون"""
        
        # 1. جلب الطلب والتأكد أنه يخص المستخدم
        order = OrderRepository.get_by_id_and_user(db, order_id, user_id)
        if not order:
            raise HTTPException(status_code=404, detail="الطلب غير موجود أو لا تملك صلاحية الوصول إليه")
            
        # 2. التأكد من أن حالة الطلب تسمح بالإلغاء
        if order.status != "PENDING":
            raise HTTPException(
                status_code=400, 
                detail="لا يمكن إلغاء الطلب لأنه قيد التجهيز أو تم شحنه. يرجى التواصل مع الدعم."
            )
            
        # 3. إرجاع الكميات إلى المخزون (Product Inventory)
        for item in order.items:
            product = ProductRepository.get_by_id(db, item.product_id)
            if product:
                product.quantity += item.quantity  # إعادة الكمية
                
        # 4. تغيير حالة الطلب إلى ملغي
        order.status = "CANCELLED"
        
        # 5. حفظ التعديلات في قاعدة البيانات
        return OrderRepository.update(db, order)

