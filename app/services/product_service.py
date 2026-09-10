# # app/services/product_service.py

# from sqlalchemy.orm import Session
# from fastapi import File, HTTPException, UploadFile
# from app.models.product import Product
# from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
# # from app.core.imagekit_client import imagekit
# import os
# import shutil
# import uuid
# if not os.path.exists("images"):
#     os.makedirs("images")

# class ProductService:
    
#     @staticmethod
#     def create(db: Session, product_in: ProductCreate) -> Product:
#         new_product = Product(**product_in.model_dump())
#         db.add(new_product)
#         db.commit()
#         db.refresh(new_product)
#         return new_product

#     @staticmethod
#     def get_all(db: Session, skip: int = 0, limit: int = 10) -> list[Product]:
#         return db.query(Product).offset(skip).limit(limit).all()

#     @staticmethod
#     def get_by_id(db: Session, product_id: int) -> Product:
#         product = db.query(Product).filter(Product.id == product_id).first()
#         if not product:
#             raise HTTPException(status_code=404, detail="المنتج غير موجود")
#         return product

#     @staticmethod
#     def delete(db: Session, product_id: int) -> dict:
#         product = ProductService.get_by_id(db, product_id)
#         db.delete(product)
#         db.commit()
#         return {"message": "تم حذف المنتج بنجاح"}

#     @staticmethod
#     def update(db: Session, product_id: int, product_in: ProductUpdate) -> Product:
#         product = ProductService.get_by_id(db, product_id)
#         update_data = product_in.model_dump(exclude_unset=True)
        
#         for key, value in update_data.items():
#             setattr(product, key, value)
            
#         db.commit()
#         db.refresh(product)
#         return product

#     # @staticmethod
#     # def upload_image(db: Session, product_id: int, file: UploadFile) -> Product:
#     #     product = ProductService.get_by_id(db, product_id)
        
#     #     if not file.content_type.startswith("image/"):
#     #         raise HTTPException(status_code=400, detail="يجب أن يكون الملف صورة")
            
#     #     try:
#     #         file_contents = file.file.read()
#     #         upload_response = imagekit.upload_file(
#     #             file=file_contents,
#     #             file_name=file.filename,
#     #             folder="/mini_commerce/products/"
#     #         )
#     #         product.image_url = upload_response.url
#     #         db.commit()
#     #         db.refresh(product)
#     #         return product
            
#     #     except Exception as e:
#     #         raise HTTPException(status_code=500, detail=f"حدث خطأ أثناء رفع الصورة: {str(e)}")

#     # @staticmethod
#     # def delete_image(db: Session, product_id: int) -> Product:
#     #     product = ProductService.get_by_id(db, product_id)
        
#     #     if not product.image_url:
#     #         raise HTTPException(status_code=400, detail="لا توجد صورة لحذفها")
        
#     #     try:
#     #         # استخراج public_id من URL الصورة
#     #         public_id = product.image_url.split("/")[-1].split(".")[0]
#     #         imagekit.delete_file(public_id)
            
#     #         product.image_url = None
#     #         db.commit()
#     #         db.refresh(product)
#     #         return product
            
#     #     except Exception as e:
#     #         raise HTTPException(status_code=500, detail=f"حدث خطأ أثناء حذف الصورة: {str(e)}")

    
#     @staticmethod
#     def upload_image(db: Session, product_id: int, file: UploadFile) -> Product:
#         # 1. التأكد أن المنتج موجود
#         product = ProductService.get_by_id(db, product_id)
        
#         # 2. التأكد من نوع الملف (صورة فقط)
#         if not file.content_type.startswith("image/"):
#             raise HTTPException(status_code=400, detail="يجب أن يكون الملف صورة")
            
#         try:
#             # 3. توليد اسم فريد وحفظ الملف محلياً
#             unique_filename = f"{uuid.uuid4()}_{file.filename}"
#             file_path = os.path.join("images", unique_filename)
            
#             with open(file_path, "wb") as buffer:
#                 shutil.copyfileobj(file.file, buffer)
            
#             # 4. حفظ مسار الصورة المحلي في قاعدة البيانات
#             product.image_url = f"/images/{unique_filename}"
            
#             db.commit()
#             db.refresh(product)
#             return product
            
#         except Exception as e:
#             raise HTTPException(status_code=500, detail=f"حدث خطأ أثناء حفظ الصورة محلياً: {str(e)}")





        # app/services/product_service.py

import os
import shutil
import uuid
from sqlalchemy.orm import Session
from fastapi import HTTPException, UploadFile

from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate
# استيراد المستودع الجديد
from app.repositories.product_repository import ProductRepository 

class ProductService:
    
    @staticmethod
    def create(db: Session, product_in: ProductCreate) -> Product:
        # نحول الـ Schema إلى قاموس (Dict) ونرسله للمستودع ليقوم بحفظه
        return ProductRepository.create(db, product_in.model_dump())

    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 10) -> list[Product]:
        return ProductRepository.get_all(db, skip, limit)

    @staticmethod
    def get_by_id(db: Session, product_id: int) -> Product:
        # نستدعي المستودع للبحث
        product = ProductRepository.get_by_id(db, product_id)
        # الخدمة هي المسؤولة عن رمي الخطأ إذا لم تجد المنتج (Business Logic)
        if not product:
            raise HTTPException(status_code=404, detail="المنتج غير موجود")
        return product

    @staticmethod
    def delete(db: Session, product_id: int) -> dict:
        product = ProductService.get_by_id(db, product_id)
        ProductRepository.delete(db, product)
        return {"message": "تم حذف المنتج بنجاح"}

    # app/services/product_service.py

# ... (الاستيرادات والدوال السابقة) ...

    @staticmethod
    def update(db: Session, product_id: int, product_in: ProductUpdate) -> Product:
        product = ProductService.get_by_id(db, product_id)
        update_data = product_in.model_dump(exclude_unset=True)
        
        # 1. تعديل خصائص الكائن برمجياً (Business Logic)
        for key, value in update_data.items():
            setattr(product, key, value)
            
        # 2. إرسال الكائن للمستودع لحفظه (Repository Pattern الحقيقي)
        return ProductRepository.update(db, product)

    @staticmethod
    def upload_image(db: Session, product_id: int, file: UploadFile) -> Product:
        product = ProductService.get_by_id(db, product_id)
        
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="يجب أن يكون الملف صورة")
            
        try:
            unique_filename = f"{uuid.uuid4()}_{file.filename}"
            file_path = os.path.join("images", unique_filename)
            
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            
            product.image_url = f"/images/{unique_filename}"
            
            # استدعاء المستودع لحفظ التعديل في الرابط
            return ProductRepository.update(db, product)
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"حدث خطأ أثناء حفظ الصورة محلياً: {str(e)}")
