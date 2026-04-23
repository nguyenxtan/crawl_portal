from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.models.job import Job
from typing import List

router = APIRouter()

class JobResponse(BaseModel):
    id: int
    type: str
    status: str
    progress: float
    total: int
    completed: int
    error_message: str | None
    created_at: str

    class Config:
        from_attributes = True

@router.get("/", response_model=List[JobResponse])
def get_jobs(db: Session = Depends(get_db)):
    jobs = db.query(Job).order_by(Job.created_at.desc()).all()
    return jobs

@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        return {"detail": "Job not found"}
    return job
