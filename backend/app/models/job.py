from sqlalchemy import Column, Integer, String, DateTime, Float, Index
from datetime import datetime
from app.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(String, nullable=False, index=True)  # "story", "chapter", etc.
    status = Column(String, default="pending", index=True)  # pending, running, done, failed
    progress = Column(Float, default=0.0)  # 0-100 percentage
    total_items = Column(Integer, default=0)  # total items to process
    processed_items = Column(Integer, default=0)  # items processed so far
    error_message = Column(String, nullable=True)
    celery_task_id = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, index=True)
    completed_at = Column(DateTime, nullable=True)

    __table_args__ = (
        Index('idx_status_created', 'status', 'created_at'),
    )
