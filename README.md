🛒 Mini Commerce API

<p align="center">
  <strong>واجهة برمجية لنظام تجارة إلكترونية باستخدام FastAPI</strong>
  <br>
  مشروع Backend يهدف إلى بناء أساس برمجي لخدمات التجارة الإلكترونية باستخدام Python وFastAPI.
</p>---

📌 نبذة عن المشروع

Mini Commerce API هو مشروع Backend تم تطويره باستخدام إطار العمل FastAPI بلغة Python، ويهدف إلى بناء واجهة برمجية لخدمات التجارة الإلكترونية.

يركز المشروع على استخدام التقنيات الحديثة في تطوير تطبيقات الخادم (Backend Development)، مع الاستفادة من FastAPI في بناء واجهات برمجية سريعة وقابلة للتطوير.

تم إعداد المشروع باستخدام نظام إدارة اعتماديات Python، مع تحديد متطلبات التشغيل وإصدارات المكتبات ضمن ملفات المشروع.

🛠️ التقنيات المستخدمة

التقنية| الاستخدام
Python 3.13+| لغة البرمجة الأساسية
FastAPI| إطار عمل تطوير REST APIs
Uvicorn| تشغيل خادم التطبيقات
Pydantic| التحقق من البيانات وإدارة نماذجها
Git & GitHub| إدارة الإصدارات والتحكم بالمصدر
uv| إدارة اعتماديات وبيئة المشروع

📂 هيكل المشروع

Mini-Commerce-API/
│
├── app/
│   └── # ملفات التطبيق والمنطق البرمجي
│
├── images/
│   └── # الصور والموارد
│
├── pyproject.toml
│   └── # إعدادات المشروع والاعتماديات
│
├── uv.lock
│   └── # تثبيت إصدارات الاعتماديات
│
└── README.md
    └── # توثيق المشروع

⚙️ متطلبات التشغيل

قبل البدء، تأكد من توفر:

- Python 3.13 أو أحدث.
- uv لإدارة الاعتماديات.
- Git.

🚀 تثبيت وتشغيل المشروع

1. استنساخ المستودع

git clone https://github.com/hossamalshraie1-bit/Commerce-Api.git

2. الانتقال إلى مجلد المشروع

cd Commerce-Api

3. تثبيت uv

pip install uv

4. تثبيت اعتماديات المشروع

uv sync

5. تشغيل التطبيق

بعد التأكد من مسار نقطة الدخول الفعلية للتطبيق، يمكن تشغيله باستخدام Uvicorn:

uv run uvicorn app.main:app --reload

ملاحظة: يفترض هذا الأمر وجود ملف "app/main.py" يحتوي على كائن FastAPI باسم "app". يجب تعديله إذا كانت نقطة الدخول مختلفة.

📚 توثيق API

يوفر FastAPI إمكانية إنشاء توثيق تفاعلي للواجهات البرمجية تلقائياً.

عند تشغيل التطبيق، يمكن الوصول إلى:

Swagger UI

http://127.0.0.1:8000/docs

ReDoc

http://127.0.0.1:8000/redoc

🎯 أهداف المشروع

- تطوير واجهات برمجية باستخدام FastAPI.
- تطبيق مفاهيم Backend Development.
- تنظيم بنية تطبيقات Python.
- إدارة اعتماديات المشروع وإصدارات المكتبات.
- بناء أساس قابل للتوسع لتطبيقات التجارة الإلكترونية.

🔗 روابط المشروع

- GitHub Repository:
  https://github.com/hossamalshraie1-bit/Commerce-Api

👨‍💻 المطور

Hosam Sadeq Alshraie

Software Engineer | Backend Developer

- GitHub: https://github.com/hossamalshraie1-bit
- LinkedIn: https://linkedin.com/in/hosam-alshraie-a467203b2

---

<p align="center">
  <strong>Mini Commerce API</strong>
  <br>
  Built with Python & FastAPI.
</p>
