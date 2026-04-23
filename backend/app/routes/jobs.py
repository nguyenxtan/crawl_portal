from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.models.job import Job
from app.models.story import Story
from app.services.crawl_job import create_crawl_job, start_story_crawl_job
from typing import List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

class JobResponse(BaseModel):
    id: int
    type: str
    status: str
    progress: float
    total_items: int
    processed_items: int
    current_item: str | None
    logs_json: str | None
    error_message: str | None
    created_at: str
    updated_at: str
    completed_at: str | None

    class Config:
        from_attributes = True

    def get_logs(self) -> list:
        """Parse logs JSON to list"""
        if not self.logs_json:
            return []
        try:
            import json
            return json.loads(self.logs_json)
        except:
            return []

class StartCrawlRequest(BaseModel):
    pass  # No parameters for now

class StartCrawlResponse(BaseModel):
    status: str
    message: str
    job_id: int
    total_stories: int

class JobStatsResponse(BaseModel):
    total_jobs: int
    pending: int
    running: int
    done: int
    failed: int

@router.get("/", response_model=List[JobResponse])
def get_jobs(db: Session = Depends(get_db)):
    """Get all jobs, sorted by creation date (newest first)"""
    jobs = db.query(Job).order_by(Job.created_at.desc()).all()
    return jobs

@router.get("/stats", response_model=JobStatsResponse)
def get_jobs_stats(db: Session = Depends(get_db)):
    """Get job statistics"""
    try:
        pending_count = db.query(Job).filter(Job.status == "pending").count()
        running_count = db.query(Job).filter(Job.status == "running").count()
        done_count = db.query(Job).filter(Job.status == "done").count()
        failed_count = db.query(Job).filter(Job.status == "failed").count()
        total_count = pending_count + running_count + done_count + failed_count

        return {
            "total_jobs": total_count,
            "pending": pending_count,
            "running": running_count,
            "done": done_count,
            "failed": failed_count
        }
    except Exception as e:
        logger.exception(f"[API] Error getting job stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: int, db: Session = Depends(get_db)):
    """Get a specific job by ID"""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.post("/crawl/start", response_model=StartCrawlResponse)
def start_crawl(
    request: StartCrawlRequest,
    db: Session = Depends(get_db)
):
    """
    Start a crawl job for all selected stories

    This endpoint:
    1. Gets all stories where is_selected = true
    2. Creates a job to track progress
    3. Processes each story
    4. Updates job progress as stories are processed
    5. Returns job details with final status
    """
    try:
        logger.info("[API] POST /api/crawl/start - Starting crawl job")

        # Get selected stories
        selected_stories = db.query(Story).filter(Story.is_selected == True).all()

        if not selected_stories:
            logger.warning("[API] No selected stories found")
            return {
                "status": "skipped",
                "message": "No stories selected for crawling",
                "job_id": 0,
                "total_stories": 0
            }

        logger.info(f"[API] Found {len(selected_stories)} selected stories")

        # Create job
        job = create_crawl_job(db, job_type="story")
        logger.info(f"[API] Job created - ID: {job.id}")

        # Start crawling
        logger.info("[API] Starting story crawl process...")
        job = start_story_crawl_job(db, job.id)

        logger.info(f"[API] ✓ Crawl job completed - ID: {job.id}, Status: {job.status}")

        return {
            "status": "success",
            "message": f"Crawl job completed - Processed {job.processed_items}/{job.total_items} stories",
            "job_id": job.id,
            "total_stories": job.total_items
        }

    except Exception as e:
        logger.exception(f"[API] ✗ Error starting crawl: {e}")
        raise HTTPException(status_code=500, detail=str(e))
