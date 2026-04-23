"""
Service for managing crawl jobs
"""

import logging
from datetime import datetime
from sqlalchemy.orm import Session
from app.models.job import Job
from app.models.story import Story

logger = logging.getLogger(__name__)

def create_crawl_job(db: Session, job_type: str = "story") -> Job:
    """
    Create a new crawl job

    Args:
        db: Database session
        job_type: Type of job (story, chapter, etc.)

    Returns:
        Job object
    """
    logger.info(f"[JOB] Creating new crawl job - type: {job_type}")

    job = Job(
        type=job_type,
        status="pending",
        progress=0.0,
        total_items=0,
        processed_items=0
    )
    db.add(job)
    db.commit()
    db.refresh(job)

    logger.info(f"[JOB] Job created - ID: {job.id}, Type: {job_type}")
    return job

def start_story_crawl_job(db: Session, job_id: int) -> Job:
    """
    Start crawling selected stories for a job

    Args:
        db: Database session
        job_id: Job ID to process

    Returns:
        Updated Job object
    """
    logger.info(f"[JOB] Starting crawl job - ID: {job_id}")

    # Get the job
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        logger.error(f"[JOB] Job not found - ID: {job_id}")
        return None

    # Get all selected stories
    selected_stories = db.query(Story).filter(Story.is_selected == True).all()

    if not selected_stories:
        logger.warning(f"[JOB] No selected stories found for job {job_id}")
        job.status = "done"
        job.progress = 100.0
        job.total_items = 0
        job.processed_items = 0
        job.completed_at = datetime.utcnow()
        db.commit()
        db.refresh(job)
        return job

    # Update job with story count
    job.status = "running"
    job.total_items = len(selected_stories)
    job.processed_items = 0
    job.progress = 0.0
    db.commit()

    logger.info(f"[JOB] Job {job_id} starting - Total stories: {job.total_items}")
    logger.info(f"[JOB] {'='*60}")

    # Process each story
    for idx, story in enumerate(selected_stories, 1):
        logger.info(f"[JOB] [{idx}/{job.total_items}] Processing: {story.title[:50]}")
        logger.debug(f"[JOB]   URL: {story.url[:60]}")
        logger.debug(f"[JOB]   Category ID: {story.category_id}")

        # Update current item being processed
        job.current_item = story.title

        # Append to logs
        log_entry = {
            "idx": idx,
            "title": story.title,
            "category_id": story.category_id,
            "url": story.url
        }
        job.append_log(log_entry)

        # Simulate crawl (for MVP, just log the story)
        # In future, this would:
        # - Fetch chapters from the story URL
        # - Parse chapter list
        # - Save chapters to database
        # - etc.

        # Update progress
        job.processed_items = idx
        job.progress = (idx / job.total_items) * 100.0

        logger.info(f"[JOB] Progress: {job.progress:.1f}% ({idx}/{job.total_items})")

        # Save progress to database
        db.commit()

    logger.info(f"[JOB] {'='*60}")
    logger.info(f"[JOB] Crawl completed for job {job_id}")

    # Mark job as done
    job.status = "done"
    job.progress = 100.0
    job.completed_at = datetime.utcnow()
    db.commit()
    db.refresh(job)

    logger.info(f"[JOB] Job {job_id} finished - Status: {job.status}, Progress: {job.progress:.1f}%")

    return job

def get_job_stats(db: Session, job_id: int = None) -> dict:
    """
    Get job statistics

    Args:
        db: Database session
        job_id: Optional job ID to get specific job stats

    Returns:
        Dictionary with job statistics
    """
    if job_id:
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            return None

        return {
            "job_id": job.id,
            "type": job.type,
            "status": job.status,
            "progress": job.progress,
            "total_items": job.total_items,
            "processed_items": job.processed_items,
            "remaining_items": job.total_items - job.processed_items
        }

    # Overall stats
    all_jobs = db.query(Job).all()
    pending_count = db.query(Job).filter(Job.status == "pending").count()
    running_count = db.query(Job).filter(Job.status == "running").count()
    done_count = db.query(Job).filter(Job.status == "done").count()
    failed_count = db.query(Job).filter(Job.status == "failed").count()

    return {
        "total_jobs": len(all_jobs),
        "pending": pending_count,
        "running": running_count,
        "done": done_count,
        "failed": failed_count
    }
