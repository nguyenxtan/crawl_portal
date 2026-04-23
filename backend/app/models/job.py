from sqlalchemy import Column, Integer, String, DateTime, Float, Index, Text
from datetime import datetime
import json
from app.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(String, nullable=False, index=True)  # "story", "chapter", etc.
    status = Column(String, default="pending", index=True)  # pending, running, done, failed
    progress = Column(Float, default=0.0)  # 0-100 percentage
    total_items = Column(Integer, default=0)  # total items to process
    processed_items = Column(Integer, default=0)  # items processed so far
    current_item = Column(String, nullable=True)  # currently processing item (story title)
    logs_json = Column(Text, nullable=True)  # JSON array of processed items
    error_message = Column(String, nullable=True)
    celery_task_id = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, index=True)
    completed_at = Column(DateTime, nullable=True)

    def get_logs(self):
        """Get logs as list"""
        if not self.logs_json:
            return []
        try:
            return json.loads(self.logs_json)
        except:
            return []

    def set_logs(self, logs_list):
        """Set logs from list"""
        self.logs_json = json.dumps(logs_list[-10:])  # Keep only last 10

    def append_log(self, item):
        """Append item to logs"""
        logs = self.get_logs()
        logs.append(item)
        self.set_logs(logs)

    __table_args__ = (
        Index('idx_status_created', 'status', 'created_at'),
    )
