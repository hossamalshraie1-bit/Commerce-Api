# app/repositories/user_repository.py

from sqlalchemy.orm import Session
from app.models.user import User

class UserRepository:
    
    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 10) -> list[User]:
        return db.query(User).offset(skip).limit(limit).all()

    @staticmethod
    def get_by_email(db: Session, email: str) -> User | None:
        """للبحث عن المستخدم بواسطة الإيميل (يفيد في التحقق من التكرار وعند تسجيل الدخول)"""
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def create(db: Session, new_user: User) -> User:
        """استلام كائن المستخدم الجاهز وحفظه في قاعدة البيانات"""
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user


    # app/repositories/user_repository.py

# ... (الكود السابق get_all, get_by_email, create) ...

    @staticmethod
    def get_by_id(db: Session, user_id: int) -> User | None:
        """جلب المستخدم بواسطة المعرف الخاص به"""
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def update(db: Session, user: User) -> User:
        """حفظ أي تعديلات تطرأ على بيانات أو حالة المستخدم"""
        db.commit()
        db.refresh(user)
        return user

