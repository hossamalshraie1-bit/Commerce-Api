# app/main.py

# alembic revision --autogenerate -m "add image_url to products"
# alembic upgrade head

# alembic revision --autogenerate -m "add cart tables"
# alembic upgrade head




# استيراد إطار العمل FastAPI لبناء التطبيق
from fastapi import FastAPI 

# استيراد إعدادات المشروع التي كتبناها في الملف السابق
from app.core.config import settings 
# --- الجديد: استيراد ملف مسارات المنتجات الذي أنشأناه للتو ---
from app.api.routes import products, analytics
from app.api.routes import users  # <--- إضافة مسار المستخدمين

from fastapi.staticfiles import StaticFiles  # <--- استيراد StaticFiles لخدمة الملفات الثابتة (مثل الصور)
# أضف الاستيراد الجديد

from app.api.routes import auth

from app.api.routes import orders # <--- السطر الجديد
import os


# 👇 أضف هذا الاستيراد
from app.middleware.logging_middleware import ProcessTimeMiddleware

from app.middleware.cors_middleware import setup_cors # 👈 استيراد دالة الـ CORS

from app.api.routes import cart  # <--- استيراد مسار السلة


from app.api.routes import admin_orders  # <--- استيراد مسار إدارة الطلبات
from app.api.routes import admin_users  # <--- استيراد مسار إدارة المستخدمين


# إنشاء النسخة الرئيسية من التطبيق (The FastAPI instance)
# نمرر لها اسم المشروع والإصدار ليتم استخدامها في واجهة Swagger التلقائية
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

# 1. تفعيل CORS Middleware أولاً (يجب أن يكون من أوائل الـ Middlewares)
setup_cors(app)


# 👇 أضف بوابة التفتيش إلى التطبيق
app.add_middleware(ProcessTimeMiddleware)

os.makedirs("images", exist_ok=True)  # <--- السطر الجديد لإنشاء مجلد الصور إذا لم يكن موجوداً
app.mount("/images", StaticFiles(directory="images"), name="images")  # <--- السطر الجديد لخدمة الملفات الثابتة


# دمج المسارات
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"]) # <--- السطر الجديد
app.include_router(orders.router, prefix="/api/orders", tags=["Orders"]) # <--- السطر الجديد
app.include_router(admin_users.router, prefix="/api/admin/users", tags=["Admin Users"])  # <--- السطر الجديد لدمج مسارات إدارة المستخدمين


app.include_router(admin_orders.router, prefix="/api/admin/orders", tags=["Admin Orders"])  # <--- السطر الجديد لدمج مسارات إدارة الطلبات


app.include_router(cart.router, prefix="/api/cart", tags=["Cart"])  # <--- السطر الجديد لدمج مسارات السلة



# --- الجديد: دمج مسارات المنتجات مع التطبيق الرئيسي ---
# نستخدم app.include_router
# prefix="/api/products" تعني أن كل المسارات في ملف products.py ستبدأ بهذا الرابط
# tags=["Products"] تستخدم لترتيب وتجميع هذه المسارات تحت عنوان "Products" في واجهة Swagger
app.include_router(products.router, prefix="/api/products", tags=["Products"])

# --- الجديد: دمج مسارات المستخدمين مع التطبيق الرئيسي ---
# نستخدم app.include_router
# prefix="/api/users" تعني أن كل المسارات في ملف users.py ستبدأ بهذا الرابط
# tags=["Users"] تستخدم لترتيب وتجميع هذه المسارات تحت عنوان "Users" في واجهة Swagger
app.include_router(users.router, prefix="/api/users", tags=["Users"])

app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics Dashboard"])

# تعريف مسار (Endpoint) رئيسي لاختبار عمل السيرفر
# نستخدم المزخرف (Decorator) app.get للإشارة إلى أن هذا المسار يستقبل طلبات من نوع GET
# المسار "/" يعني الصفحة الرئيسية أو الجذرية للـ API
@app.get("/") 
def read_root():
    # الدالة تقوم بإرجاع قاموس (Dictionary) يحتوي على رسالة ترحيبية
    # FastAPI سيقوم تلقائياً بتحويل هذا القاموس إلى صيغة JSON وإرساله للمستخدم
    return {
        "message": "مرحباً بك في Mini Commerce API!",
        "status": "Server is running successfully"
    }
