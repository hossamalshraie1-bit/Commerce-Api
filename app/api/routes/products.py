# # app/api/routes/products.py

# from fastapi import APIRouter, HTTPException, Depends, File, UploadFile
# from sqlalchemy.orm import Session
# from typing import List

# # استيراد الـ Schemas (التي تحمي البيانات من وإلى المستخدم)
# # from app.schemas.product import ProductCreate, ProductResponse

# # أضف هذا الاستيراد في بداية الملف:
# from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate


# # استيراد الـ Model (الذي يمثل الجدول في قاعدة البيانات)
# from app.models.product import Product

# # استيراد دالة الاتصال بقاعدة البيانات
# from app.api.dependencies import get_db

# from app.api.dependencies import get_current_admin_user
# from app.models.user import User

# # تأكد من وجود هذه الاستيرادات في أعلى الملف
# import shutil
# import os
# import uuid
# # from fastapi import UploadFile, File, HTTPException, Depends



# router = APIRouter()

# # ---------------------------------------------------------
# # 1. إنشاء منتج (Create)
# # ---------------------------------------------------------
# @router.post("/", response_model=ProductResponse)
# def create_product(
#     product_in: ProductCreate, 
#     # استخدام Depends يحقن جلسة قاعدة البيانات (db) في هذه الدالة عند كل طلب
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_admin_user)  # <--- هذا هو الحارس الذي يمنع الدخول!
# ):
#     """إنشاء منتج جديد وحفظه في قاعدة البيانات"""
    
#     # 1. تحويل البيانات القادمة من Pydantic إلى الكلاس الخاص بقاعدة البيانات (Product)
#     # استخدام ** يقوم بفك القاموس (Unpacking) لتمرير الحقول مباشرة
#     new_product = Product(**product_in.model_dump())
    
#     # 2. إضافة المنتج إلى جلسة قاعدة البيانات الحالية
#     db.add(new_product)
    
#     # 3. تأكيد الحفظ الفعلي في PostgreSQL (Commit)
#     db.commit()
    
#     # 4. تحديث الكائن لكي يحصل على الـ ID الذي ولدته قاعدة البيانات
#     db.refresh(new_product)
    
#     return new_product


# # ---------------------------------------------------------
# # 2. جلب جميع المنتجات (Read All)
# # ---------------------------------------------------------
# @router.get("/", response_model=List[ProductResponse])
# def get_all_products(
#     skip: int = 0, 
#     limit: int = 10, 
#     db: Session = Depends(get_db)
# ):
#     """جلب قائمة المنتجات مع الفلترة والتقسيم"""
    
#     # استخدام SQLAlchemy للاستعلام: SELECT * FROM products OFFSET {skip} LIMIT {limit}
#     products = db.query(Product).offset(skip).limit(limit).all()
#     return products


# # ---------------------------------------------------------
# # 3. جلب منتج واحد (Read One)
# # ---------------------------------------------------------
# @router.get("/{product_id}", response_model=ProductResponse)
# def get_product_by_id(
#     product_id: int, 
#     db: Session = Depends(get_db)
# ):
#     """جلب تفاصيل منتج معين بواسطة الـ ID"""
    
#     # الاستعلام: SELECT * FROM products WHERE id = {product_id}
#     # نستخدم .first() لجلب أول نتيجة أو None إذا لم يجد شيئاً
#     product = db.query(Product).filter(Product.id == product_id).first()
    
#     if not product:
#         raise HTTPException(status_code=404, detail="المنتج غير موجود")
        
#     return product


# # ---------------------------------------------------------
# # 4. حذف منتج (Delete)
# # ---------------------------------------------------------
# @router.delete("/{product_id}")
# def delete_product(
#     product_id: int, 
#     db: Session = Depends(get_db)
# ):
#     """حذف منتج من قاعدة البيانات"""
    
#     product = db.query(Product).filter(Product.id == product_id).first()
    
#     if not product:
#         raise HTTPException(status_code=404, detail="المنتج غير موجود لحذفه")
        
#     # حذف المنتج من الجلسة
#     db.delete(product)
#     # تأكيد الحذف
#     db.commit()
    
#     return {"message": "تم حذف المنتج بنجاح"}



# # ثم أضف هذه الدالة في نهاية الملف:

# # ---------------------------------------------------------
# # 5. تحديث منتج (Update)
# # ---------------------------------------------------------
# @router.patch("/{product_id}", response_model=ProductResponse)
# def update_product(
#     product_id: int, 
#     product_in: ProductUpdate, # نستخدم مخطط التحديث الذي أنشأناه
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_admin_user)  # <--- هذا هو الحارس الذي يمنع الدخول!
# ):
#     """تحديث بيانات منتج موجود"""
    
#     # 1. البحث عن المنتج
#     product = db.query(Product).filter(Product.id == product_id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="المنتج غير موجود")
        
#     # 2. تحويل البيانات المرسلة إلى قاموس مع تجاهل الحقول الفارغة
#     update_data = product_in.model_dump(exclude_unset=True)
    
#     # 3. تحديث الكائن الموجود بالبيانات الجديدة
#     for key, value in update_data.items():
#         setattr(product, key, value)
        
#     # 4. حفظ التعديلات
#     db.commit()
#     db.refresh(product)
    
#     return product


# # # إضافة الاستيرادات في أعلى الملف
# # from fastapi import UploadFile, File
# # from app.core.imagekit_client import imagekit

# # # ... (المسارات السابقة) ...

# # # ---------------------------------------------------------
# # # رفع صورة للمنتج (محمي للإدمن فقط)
# # # ---------------------------------------------------------
# # @router.post("/{product_id}/image", response_model=ProductResponse)
# # def upload_product_image(
# #     product_id: int,
# #     file: UploadFile = File(...),
# #     db: Session = Depends(get_db),
# #     current_user: User = Depends(get_current_admin_user)
# # ):
# #     """رفع صورة لمنتج موجود مسبقاً باستخدام ImageKit"""
    
# #     # 1. التأكد أن المنتج موجود
# #     product = db.query(Product).filter(Product.id == product_id).first()
# #     if not product:
# #         raise HTTPException(status_code=404, detail="المنتج غير موجود")
        
# #     # 2. التأكد من نوع الملف (صورة فقط)
# #     if not file.content_type.startswith("image/"):
# #         raise HTTPException(status_code=400, detail="يجب أن يكون الملف صورة")
        
# #     try:
# #         # 3. قراءة محتوى الملف
# #         file_contents = file.file.read()
        
# #         # 4. الرفع إلى ImageKit
# #         # سيقوم بإنشاء اسم فريد للصورة تلقائياً
# #         upload_response = imagekit.upload_file(
# #             file=file_contents,
# #             file_name=file.filename,
# #             folder="/mini_commerce/products/" # ترتيب الصور في مجلد
# #         )
        
# #         # 5. حفظ الرابط القادم من ImageKit في قاعدة البيانات
# #         product.image_url = upload_response.url
# #         db.commit()
# #         db.refresh(product)
        
# #         return product
        
# #     except Exception as e:
# #         raise HTTPException(status_code=500, detail=f"حدث خطأ أثناء رفع الصورة: {str(e)}")


# # ---------------------------------------------------------
# # رفع صورة للمنتج محلياً (محمي للإدمن فقط)
# # ---------------------------------------------------------
# @router.post("/{product_id}/image", response_model=ProductResponse)
# def upload_product_image_local(
#     product_id: int,
#     file: UploadFile = File(...),
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_admin_user)
# ):
#     """رفع صورة لمنتج وحفظها محلياً في مجلد images"""
    
#     product = db.query(Product).filter(Product.id == product_id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="المنتج غير موجود")
        
#     if not file.content_type.startswith("image/"):
#         raise HTTPException(status_code=400, detail="يجب أن يكون الملف صورة")
        
#     try:
#         # 1. توليد اسم فريد للصورة للحماية من التكرار (مثال: 123e4567-e89b..._photo.jpg)
#         unique_filename = f"{uuid.uuid4()}_{file.filename}"
        
#         # 2. تحديد مسار الحفظ المحلي
#         file_path = os.path.join("images", unique_filename)
        
#         # 3. حفظ الملف في المجلد (نسخ البيانات من الذاكرة إلى القرص الصلب)
#         with open(file_path, "wb") as buffer:
#             shutil.copyfileobj(file.file, buffer)
        
#         # 4. حفظ رابط الصورة النسبي في قاعدة البيانات
#         # هذا الرابط سيعمل لأننا استخدمنا StaticFiles في main.py
#         product.image_url = f"/images/{unique_filename}"
        
#         db.commit()
#         db.refresh(product)
        
#         return product
        
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"حدث خطأ أثناء حفظ الصورة: {str(e)}")



# app/api/routes/products.py

from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session
from typing import List

from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from app.models.user import User
from app.api.dependencies import get_db, get_current_admin_user
from app.services.product_service import ProductService

router = APIRouter()

@router.post("/", response_model=ProductResponse)
def create_product(
    product_in: ProductCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    return ProductService.create(db, product_in)

@router.get("/", response_model=List[ProductResponse])
def get_all_products(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return ProductService.get_all(db, skip, limit)

@router.get("/{product_id}", response_model=ProductResponse)
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    return ProductService.get_by_id(db, product_id)

@router.delete("/{product_id}")
def delete_product(
    product_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    # لاحظ أننا استخدمنا الحارس current_user هنا أيضاً لحماية مسار الحذف
    return ProductService.delete(db, product_id)

@router.patch("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int, 
    product_in: ProductUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    # وتمت إضافة الحارس هنا لحماية التحديث
    return ProductService.update(db, product_id, product_in)

# @router.post("/{product_id}/image", response_model=ProductResponse)
# def upload_product_image(
#     product_id: int,
#     file: UploadFile = File(...),
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_admin_user)
# ):
#     return ProductService.upload_image(db, product_id, file)


# app/api/routes/products.py

@router.post("/{product_id}/image", response_model=ProductResponse)
def upload_product_image_local(
    product_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    # نستدعي الخدمة التي ستقوم بحفظ الصورة في مجلد images
    return ProductService.upload_image(db, product_id, file)
