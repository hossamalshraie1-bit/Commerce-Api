# app/db/base.py

# استيراد الدالة التي تنشئ الكلاس الأساسي
from sqlalchemy.orm import declarative_base

# إنشاء الكلاس الأساسي (Base)
# أي كلاس سننشئه لاحقاً ليمثل جدولاً في قاعدة البيانات، يجب أن يرث من هذا الـ Base
Base = declarative_base()
