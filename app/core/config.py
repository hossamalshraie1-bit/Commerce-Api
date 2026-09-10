# app/core/config.py

# استيراد BaseSettings من pydantic_settings
# هذه الأداة ممتازة لأنها تقرأ الإعدادات من ملفات البيئة (.env) وتقوم بالتحقق من صحة أنواع البيانات (Validation)
from pydantic_settings import BaseSettings

# إنشاء كلاس Settings الذي يرث من BaseSettings
class Settings(BaseSettings):
    # تعريف اسم المشروع، نوع البيانات هو نص (str)
    # هذا الاسم سيظهر لاحقاً كعنوان في واجهة التوثيق (Swagger)
    PROJECT_NAME: str = "Mini Commerce API"
    
    # تعريف رقم إصدار الـ API
    VERSION: str = "1.0.0"
    
    # أضفنا هذا السطر: Pydantic سيبحث تلقائياً في ملف .env عن متغير اسمه DATABASE_URL
    DATABASE_URL: str

    # أضف هذه الأسطر تحت DATABASE_URL
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # إعدادات ImageKit
    IMAGEKIT_PUBLIC_KEY: str
    IMAGEKIT_PRIVATE_KEY: str
    IMAGEKIT_URL_ENDPOINT: str

    # كلاس داخلي باسم Config لإخبار Pydantic من أين يقرأ الإعدادات الإضافية
    class Config:
        # تحديد اسم ملف البيئة الذي سيحتوي على الأسرار لاحقاً
        env_file = ".env"

# إنشاء نسخة (Object) من الكلاس لتكون جاهزة للاستيراد والاستخدام في أي ملف آخر في المشروع
settings = Settings()
