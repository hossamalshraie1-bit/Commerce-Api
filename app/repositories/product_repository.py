# app/repositories/product_repository.py

from sqlalchemy.orm import Session
from app.models.product import Product

class ProductRepository:
    
    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 10) -> list[Product]:
        return db.query(Product).offset(skip).limit(limit).all()

    @staticmethod
    def get_by_id(db: Session, product_id: int) -> Product | None:
        return db.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def create(db: Session, product_data: dict) -> Product:
        new_product = Product(**product_data)
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return new_product

    @staticmethod
    def delete(db: Session, product: Product) -> None:
        db.delete(product)
        db.commit()

    @staticmethod
    def update(db: Session, product: Product) -> Product:
        """حفظ التعديلات التي طرأت على كائن المنتج في قاعدة البيانات"""
        db.commit()
        db.refresh(product)
        return product