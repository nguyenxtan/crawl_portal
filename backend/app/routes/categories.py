from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.models.category import Category
from typing import List

router = APIRouter()

class CategoryResponse(BaseModel):
    id: int
    name: str
    slug: str

    class Config:
        from_attributes = True

@router.get("/", response_model=List[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    categories = db.query(Category).all()
    return categories

@router.post("/fetch")
def fetch_categories(db: Session = Depends(get_db)):
    try:
        from app.services.crawler import fetch_categories_from_source
        categories_data = fetch_categories_from_source()

        for cat_data in categories_data:
            existing = db.query(Category).filter(
                Category.external_id == cat_data.get("id")
            ).first()

            if not existing:
                category = Category(
                    name=cat_data.get("name"),
                    slug=cat_data.get("slug"),
                    external_id=cat_data.get("id")
                )
                db.add(category)

        db.commit()
        return {"status": "success", "message": f"Fetched {len(categories_data)} categories"}

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
