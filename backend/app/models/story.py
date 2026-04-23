from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Index, Boolean
from datetime import datetime
from app.database import Base

class Story(Base):
    __tablename__ = "stories"

    id = Column(Integer, primary_key=True, index=True)
    category_id = Column(Integer, ForeignKey("categories.id"), index=True)
    title = Column(String, nullable=False)
    url = Column(String, unique=True, nullable=False, index=True)
    is_selected = Column(Boolean, default=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    __table_args__ = (
        Index('idx_category_created', 'category_id', 'created_at'),
        Index('idx_selected_category', 'is_selected', 'category_id'),
    )
