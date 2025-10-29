"""
SQLAlchemy ORM models.
"""
from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
import uuid

Base = declarative_base()

class Task(Base):
    """Represents an auto-apply task."""
    __tablename__ = 'tasks'

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    status = Column(String, default='pending')
    candidate_name = Column(String, nullable=True)
    candidate_email = Column(String, nullable=True)
    resume_text = Column(Text, nullable=True)
    job_title = Column(String, nullable=True)
    job_description = Column(Text, nullable=True)
    fit_score = Column(String, nullable=True)
    screenshot_path = Column(String, nullable=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
