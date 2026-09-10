# app/middleware/logging_middleware.py

import time
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

# إعداد الـ Logger لطباعة رسائل ملونة أو واضحة في الـ Terminal
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ProcessTimeMiddleware(BaseHTTPMiddleware):
    """
    بوابة تفتيش تراقب وقت دخول الطلب ووقت خروج الاستجابة،
    وتقوم بحساب الوقت المستغرق بالملي ثانية.
    """
    async def dispatch(self, request: Request, call_next):
        # 1. تسجيل وقت دخول الطلب
        start_time = time.time()
        
        # 2. طباعة مسار الطلب القادم (مثال: GET /api/products)
        logger.info(f"📥 Incoming Request: {request.method} {request.url.path}")
        
        # 3. تمرير الطلب إلى التطبيق (للمسارات والخدمات) ليتم تنفيذه
        response = await call_next(request)
        
        # 4. حساب الوقت بعد انتهاء التطبيق من معالجة الطلب
        process_time = time.time() - start_time
        process_time_ms = round(process_time * 1000, 2) # تحويله إلى ملي ثانية
        
        # 5. طباعة وقت الاستجابة وحالة الرد
        logger.info(f"📤 Outgoing Response: {response.status_code} | Time: {process_time_ms} ms")
        
        # 6. إضافة الوقت المستغرق كمعلومة خفية (Header) في الرد الموجه للعميل
        response.headers["X-Process-Time-Ms"] = str(process_time_ms)
        
        return response
