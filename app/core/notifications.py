# app/core/notifications.py

import time
from datetime import datetime

def send_order_confirmation_email(email: str, order_id: int, total_price: float):
    """
    دالة تحاكي إرسال بريد إلكتروني.
    في المشاريع الحقيقية، هنا نستخدم مكتبات مثل smtplib أو خدمات مثل SendGrid.
    """
    print(f"[{datetime.now().strftime('%H:%M:%S')}] ⏳ جاري إرسال الإيميل إلى {email}...")
    
    # تأخير وهمي لمدة 5 ثوانٍ لمحاكاة بطء شبكة الإنترنت أو خوادم الإيميل
    time.sleep(5) 
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ تم إرسال فاتورة الطلب رقم #{order_id} بنجاح! الإجمالي: {total_price}$")
