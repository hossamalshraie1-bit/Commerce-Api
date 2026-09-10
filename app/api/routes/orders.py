# app/api/routes/orders.py

from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List

from app.api.dependencies import get_db, get_current_active_user
from app.models.user import User
from app.models.product import Product
from app.models.order import Order, OrderItem
from app.schemas.order import OrderCreate, OrderResponse

from app.core.notifications import send_order_confirmation_email
from app.services.order_service import OrderService

router = APIRouter()

@router.post("/", response_model=OrderResponse)
def create_order(
    background_tasks: BackgroundTasks,
    order_in: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user) # العميل الحالي
):
    """إنشاء طلب شراء باستخدام طبقة الخدمات"""
    # 👇 سطر واحد فقط يستدعي المنطق بالكامل!
    return OrderService.create_order(
        db=db, 
        order_in=order_in, 
        user_id=current_user.id, 
        user_email=current_user.email, 
        bg_tasks=background_tasks
    )
    # """إنشاء طلب شراء جديد (خصم المخزون وحساب السعر)"""
    
    # if not order_in.items:
    #     raise HTTPException(status_code=400, detail="الطلب فارغ، لا يحتوي على منتجات")

    # total_price = 0.0
    # order_items_db = []

    # # 1. إنشاء سجل الطلب الأساسي أولاً (لن نحفظه نهائياً إلا بعد التحقق من كل شيء)
    # new_order = Order(
    #     user_id=current_user.id,
    #     status="PENDING",
    #     total_price=0.0 # سنحدثه بعد قليل
    # )
    # db.add(new_order)
    # db.flush() # flush تقوم بإعطاء الطلب ID مؤقت بدون عمل Commit نهائي
    
    # # 2. المرور على كل منتج طلبه العميل
    # for item in order_in.items:
    #     # جلب المنتج من قاعدة البيانات
    #     product = db.query(Product).filter(Product.id == item.product_id).first()
        
    #     if not product:
    #         raise HTTPException(status_code=404, detail=f"المنتج رقم {item.product_id} غير موجود")
            
    #     if not product.is_active:
    #         raise HTTPException(status_code=400, detail=f"المنتج {product.name} غير متاح حالياً")
            
    #     if product.quantity < item.quantity:
    #         # إذا لم تكن الكمية تكفي، نرفض الطلب بأكمله (الـ Transaction سيلغى تلقائياً ولن يحفظ شيء)
    #         raise HTTPException(status_code=400, detail=f"الكمية المتوفرة من {product.name} لا تكفي. المتاح: {product.quantity}")
            
    #     # 3. خصم الكمية من المخزون
    #     product.quantity -= item.quantity
        
    #     # 4. حساب السعر
    #     item_total = product.price * item.quantity
    #     total_price += item_total
        
    #     # 5. تجهيز تفاصيل الطلب
    #     new_order_item = OrderItem(
    #         order_id=new_order.id,
    #         product_id=product.id,
    #         quantity=item.quantity,
    #         unit_price=product.price
    #     )
    #     db.add(new_order_item)

    # # تحديث إجمالي السعر في الطلب
    # new_order.total_price = total_price
    
    # # 6. الحفظ النهائي لكل العمليات (Commit Transaction)
    # # إذا حصل أي خطأ قبل هذا السطر، لن يتم حفظ الطلب ولن يخصم المخزون!
    # db.commit()
    # db.refresh(new_order)
    
    # # إضافة مهمة خلفية لإرسال تأكيد الطلب عبر البريد الإلكتروني
    # background_tasks.add_task(send_order_confirmation_email, current_user.email, new_order.id, new_order.total_price)

    # return new_order

@router.get("/my-orders", response_model=List[OrderResponse])
def get_my_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """جلب قائمة طلبات العميل الحالي"""
    orders = db.query(Order).filter(Order.user_id == current_user.id).all()
    return orders


@router.post("/checkout", response_model=OrderResponse)
def checkout(
    bg_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    إتمام الشراء: 
    يقوم بقراءة سلة المستخدم، تحويلها إلى طلب، خصم المنتجات من المخزون، تفريغ السلة، وإرسال إيميل التأكيد.
    """
    return OrderService.checkout_cart(
        db=db, 
        user_id=current_user.id, 
        user_email=current_user.email, 
        bg_tasks=bg_tasks
    )



# داخل app/api/routes/orders.py

@router.patch("/{order_id}/cancel", response_model=OrderResponse)
def cancel_my_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    إلغاء الطلب من قبل العميل:
    يُسمح بذلك فقط إذا كان الطلب قيد الانتظار (PENDING). سيتم إرجاع كميات المنتجات للمخزون.
    """
    return OrderService.cancel_user_order(db, order_id, current_user.id)
