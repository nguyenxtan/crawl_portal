from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.models.story import Story
from typing import List

router = APIRouter()

class StoryResponse(BaseModel):
    id: int
    title: str
    link: str
    category_id: int

    class Config:
        from_attributes = True

@router.get("/category/{category_id}", response_model=List[StoryResponse])
def get_stories_by_category(category_id: int, db: Session = Depends(get_db)):
    stories = db.query(Story).filter(Story.category_id == category_id).all()
    return stories

@router.post("/fetch/{category_id}")
def fetch_stories(category_id: int, db: Session = Depends(get_db)):
    try:
        from app.services.crawler import fetch_stories_from_source

        stories_data = fetch_stories_from_source(category_id)

        for story_data in stories_data:
            existing = db.query(Story).filter(
                Story.link == story_data.get("link")
            ).first()

            if not existing:
                story = Story(
                    title=story_data.get("title"),
                    link=story_data.get("link"),
                    category_id=category_id,
                    external_id=story_data.get("id")
                )
                db.add(story)

        db.commit()
        return {"status": "success", "message": f"Fetched {len(stories_data)} stories"}

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
