from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.models.category import Category
from typing import List
from app.services.crawler import fetch_categories_from_source

router = APIRouter()

class CategoryResponse(BaseModel):
    id: int
    name: str
    slug: str

    class Config:
        from_attributes = True

class FetchResponse(BaseModel):
    status: str
    message: str
    count: int
    new_count: int

@router.get("/", response_model=List[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    """Get all categories from database"""
    categories = db.query(Category).order_by(Category.name).all()
    return categories

@router.post("/fetch", response_model=FetchResponse)
def fetch_categories(db: Session = Depends(get_db)):
    """Fetch categories from metruyenchu and save to database"""
    try:
        categories_data = fetch_categories_from_source()

        if not categories_data:
            raise HTTPException(status_code=500, detail="Failed to fetch categories from source")

        new_count = 0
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
                new_count += 1

        db.commit()
        return {
            "status": "success",
            "message": f"Fetched and saved {len(categories_data)} categories",
            "count": len(categories_data),
            "new_count": new_count
        }

    except HTTPException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
