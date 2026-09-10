# app/middleware/cors_middleware.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

def setup_cors(app: FastAPI):
    """
    إعداد سياسة CORS للسماح للواجهات الأمامية بالاتصال بالـ API.
    """
    
    # قائمة النطاقات (Domains) المسموح لها بالاتصال بالسيرفر.
    # يمكنك لاحقاً إضافة نطاق موقعك الحقيقي هنا (مثلاً: https://yemencars.com)
    allowed_origins = [
        "http://localhost:3000",  # البورت الافتراضي لـ React / Next.js
        "http://localhost:5173",  # البورت الافتراضي لـ Vite
        "http://127.0.0.1:8000",
        "*" # (مؤقتاً في بيئة التطوير نضع نجمة للسماح للجميع، في الإنتاج يفضل تحديد النطاقات بدقة)
    ]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,    # من المسموح له بالاتصال؟
        allow_credentials=True,           # هل نسمح بإرسال ملفات تعريف الارتباط (Cookies)؟
        allow_methods=["*"],              # السماح بجميع العمليات (GET, POST, PATCH, DELETE)
        allow_headers=["*"],              # السماح بجميع الترويسات (مثل Authorization للـ Token)
    )
