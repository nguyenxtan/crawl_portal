from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    slug = Column(String, unique=True)
    external_id = Column(String, unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
