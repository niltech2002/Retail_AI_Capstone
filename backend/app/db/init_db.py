from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.product import Product
from app.seed.mock_catalog import MOCK_PRODUCTS


def seed_database() -> None:
    db: Session = SessionLocal()
    try:
        existing = db.execute(select(Product.id)).first()
        if existing:
            return

        for item in MOCK_PRODUCTS:
            db.add(Product(**item))

        db.commit()
    finally:
        db.close()
