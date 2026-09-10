# app/db/session.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# 1. إنشاء المحرك (Engine)
# هو المسؤول عن فتح الاتصال الفعلي مع PostgreSQL باستخدام الرابط الموجود في الإعدادات
engine = create_engine(settings.DATABASE_URL)

# 2. إنشاء مصنع الجلسات (SessionLocal)
# نستخدم autocommit=False لكي نتحكم نحن متى نحفظ البيانات (commit)
# نستخدم autoflush=False لمنع الإرسال التلقائي للبيانات غير المكتملة
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
