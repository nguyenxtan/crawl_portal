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

class SelectStoriesRequest(BaseModel):
    story_ids: list[int]

    class Config:
        json_schema_extra = {
            "example": {
                "story_ids": [1, 2, 3, 5, 8]
            }
        }

class SelectStoriesResponse(BaseModel):
    status: str
    message: str
    count: int

class BulkUpdateResponse(BaseModel):
    status: str
    message: str
    updated_count: int

@router.get("/", response_model=List[StoryResponse])
def get_stories(
    category_id: int = None,
    selected: bool = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get stories with optional filtering

    Query Parameters:
    - category_id: Filter by category (optional)
    - selected: Filter by selection status (true/false/null for all)
    - skip: Number of stories to skip (default: 0)
    - limit: Number of stories to return (default: 100)
    """
    query = db.query(Story)

    # Filter by category if provided
    if category_id is not None:
        query = query.filter(Story.category_id == category_id)

    # Filter by selection status if provided
    if selected is not None:
        query = query.filter(Story.is_selected == selected)

    stories = query.offset(skip).limit(limit).all()
    return stories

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

@router.post("/select", response_model=SelectStoriesResponse)
def select_stories(
    request: SelectStoriesRequest,
    db: Session = Depends(get_db)
):
    """
    Mark stories as selected for crawling

    Request body should contain list of story IDs to select.
    """
    try:
        logger.info(f"[API] POST /api/stories/select - selecting {len(request.story_ids)} stories")

        if not request.story_ids:
            logger.warning("[API] Empty story_ids list provided")
            return {
                "status": "success",
                "message": "No stories to select",
                "count": 0
            }

        # Fetch stories to verify they exist
        stories = db.query(Story).filter(Story.id.in_(request.story_ids)).all()

        if not stories:
            logger.error(f"[API] No stories found with IDs: {request.story_ids}")
            raise HTTPException(status_code=404, detail="No stories found with provided IDs")

        logger.info(f"[API] Found {len(stories)} stories to select")

        # Update selection status
        updated_count = 0
        for story in stories:
            if not story.is_selected:
                story.is_selected = True
                updated_count += 1
                logger.debug(f"[DB] Selected story: {story.title[:50]}")

        db.commit()
        logger.info(f"[API] ✓ Selected {updated_count} stories (total in request: {len(request.story_ids)})")

        return {
            "status": "success",
            "message": f"Selected {updated_count} stories",
            "count": updated_count
        }

    except HTTPException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        logger.exception(f"[API] ✗ Error in select_stories: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/deselect", response_model=SelectStoriesResponse)
def deselect_stories(
    request: SelectStoriesRequest,
    db: Session = Depends(get_db)
):
    """
    Unmark stories as selected
    """
    try:
        logger.info(f"[API] POST /api/stories/deselect - deselecting {len(request.story_ids)} stories")

        if not request.story_ids:
            logger.warning("[API] Empty story_ids list provided")
            return {
                "status": "success",
                "message": "No stories to deselect",
                "count": 0
            }

        # Fetch stories
        stories = db.query(Story).filter(Story.id.in_(request.story_ids)).all()

        if not stories:
            logger.error(f"[API] No stories found with IDs: {request.story_ids}")
            raise HTTPException(status_code=404, detail="No stories found with provided IDs")

        logger.info(f"[API] Found {len(stories)} stories to deselect")

        # Update selection status
        updated_count = 0
        for story in stories:
            if story.is_selected:
                story.is_selected = False
                updated_count += 1
                logger.debug(f"[DB] Deselected story: {story.title[:50]}")

        db.commit()
        logger.info(f"[API] ✓ Deselected {updated_count} stories")

        return {
            "status": "success",
            "message": f"Deselected {updated_count} stories",
            "count": updated_count
        }

    except HTTPException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        logger.exception(f"[API] ✗ Error in deselect_stories: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/clear-selection", response_model=BulkUpdateResponse)
def clear_all_selection(
    category_id: int = None,
    db: Session = Depends(get_db)
):
    """
    Clear selection for all stories or a specific category

    Query Parameters:
    - category_id (optional): Clear selection only for this category
    """
    try:
        query = db.query(Story).filter(Story.is_selected == True)

        if category_id is not None:
            query = query.filter(Story.category_id == category_id)
            logger.info(f"[API] Clearing selection for category {category_id}")
        else:
            logger.info(f"[API] Clearing selection for all stories")

        updated_count = query.update({Story.is_selected: False})
        db.commit()

        logger.info(f"[API] ✓ Cleared selection for {updated_count} stories")

        return {
            "status": "success",
            "message": f"Cleared selection for {updated_count} stories",
            "updated_count": updated_count
        }

    except Exception as e:
        db.rollback()
        logger.exception(f"[API] ✗ Error in clear_all_selection: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/selection/count", response_model=dict)
def get_selection_stats(
    category_id: int = None,
    db: Session = Depends(get_db)
):
    """
    Get selection statistics
    """
    try:
        query_total = db.query(Story)
        query_selected = db.query(Story).filter(Story.is_selected == True)

        if category_id is not None:
            query_total = query_total.filter(Story.category_id == category_id)
            query_selected = query_selected.filter(Story.category_id == category_id)

        total_count = query_total.count()
        selected_count = query_selected.count()

        return {
            "total": total_count,
            "selected": selected_count,
            "unselected": total_count - selected_count,
            "percentage": round((selected_count / total_count * 100), 2) if total_count > 0 else 0
        }

    except Exception as e:
        logger.exception(f"[API] ✗ Error in get_selection_stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))
