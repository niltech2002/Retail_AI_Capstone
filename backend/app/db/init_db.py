from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.synthetic_data import load_product_seed_data
from app.db.session import SessionLocal
from app.models.product import Product


def seed_database() -> None:
    db: Session = SessionLocal()
    try:
        existing_products = {
            product.id: product
            for product in db.scalars(select(Product)).all()
        }

        for item in load_product_seed_data():
            product_id = item["id"]
            if product_id in existing_products:
                existing = existing_products[product_id]
                for field, value in item.items():
                    setattr(existing, field, value)
            else:
                db.add(Product(**item))

        db.commit()
    finally:
        db.close()
