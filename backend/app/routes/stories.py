from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.models.story import Story
from app.models.category import Category
from typing import List
from app.services.crawler import fetch_stories_from_source
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

class FetchStoriesRequest(BaseModel):
    category_id: int
    max_pages: int = 5

    class Config:
        json_schema_extra = {
            "example": {
                "category_id": 1,
                "max_pages": 5
            }
        }

class StoryResponse(BaseModel):
    id: int
    title: str
    url: str
    category_id: int

    class Config:
        from_attributes = True

class FetchStoriesResponse(BaseModel):
    status: str
    message: str
    count: int
    new_count: int

@router.get("/category/{category_id}", response_model=List[StoryResponse])
def get_stories_by_category(
    category_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get stories by category ID"""
    stories = db.query(Story).filter(
        Story.category_id == category_id
    ).offset(skip).limit(limit).all()
    return stories

@router.get("/{story_id}", response_model=StoryResponse)
def get_story(story_id: int, db: Session = Depends(get_db)):
    """Get single story by ID"""
    story = db.query(Story).filter(Story.id == story_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="Story not found")
    return story

@router.post("/fetch", response_model=FetchStoriesResponse)
def fetch_stories(
    request: FetchStoriesRequest,
    db: Session = Depends(get_db)
):
    """
    Fetch stories for a category and save to database

    Args:
        category_id: Category ID to crawl
        max_pages: Maximum pages to crawl (default: 5 for MVP)
    """
    try:
        logger.info(f"[API] POST /api/stories/fetch started - category_id={request.category_id}, max_pages={request.max_pages}")

        # Get category from database
        category = db.query(Category).filter(
            Category.id == request.category_id
        ).first()

        if not category:
            logger.error(f"[API] Category not found: {request.category_id}")
            raise HTTPException(status_code=404, detail=f"Category {request.category_id} not found")

        logger.info(f"[API] Category found: {category.name}")
        logger.info(f"[API] Category URL (from DB): {category.slug}")
        logger.info(f"[API] Starting crawl with max_pages={request.max_pages}")

        # Build category URL (assuming metruyenchu structure)
        from app.config import settings
        base_url = "https://metruyenchu.com"
        category_url = f"{base_url}/the-loai/{category.slug}"

        # Crawl stories from source
        stories_data = fetch_stories_from_source(category_url, max_pages=request.max_pages)

        if not stories_data:
            logger.warning(f"[API] No stories found for category: {category.name}")
            return {
                "status": "success",
                "message": f"No stories found for category {category.name}",
                "count": 0,
                "new_count": 0
            }

        logger.info(f"[API] Crawled {len(stories_data)} stories, now saving to DB...")

        new_count = 0
        for story_data in stories_data:
            # Check if story already exists
            existing = db.query(Story).filter(
                Story.url == story_data.get("url")
            ).first()

            if not existing:
                story = Story(
                    title=story_data.get("title"),
                    url=story_data.get("url"),
                    category_id=request.category_id
                )
                db.add(story)
                new_count += 1
                logger.debug(f"[DB] New story: {story_data.get('title')[:50]}")
            else:
                logger.debug(f"[SKIP] Story already exists: {story_data.get('url')[:50]}")

        db.commit()
        logger.info(f"[API] ✓ Saved {new_count} new stories to database (total crawled: {len(stories_data)})")

        return {
            "status": "success",
            "message": f"Fetched and saved stories for {category.name}",
            "count": len(stories_data),
            "new_count": new_count
        }

    except HTTPException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        logger.exception(f"[API] ✗ Error in fetch_stories: {e}")
        raise HTTPException(status_code=500, detail=str(e))
