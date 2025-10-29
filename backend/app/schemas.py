"""
Pydantic schemas for FastAPI request/response payloads.
"""
from pydantic import BaseModel
from typing import Optional

class ApplyIn(BaseModel):
    candidate_name: Optional[str]
    candidate_email: Optional[str]
    resume_text: Optional[str]
    job_title: Optional[str]
    job_description: Optional[str]

class ApplyOut(BaseModel):
    task_id: str
    status: str

class TaskStatusOut(BaseModel):
    task_id: str
    status: str
    screenshot: Optional[str]
    error_message: Optional[str]
    fit_score: Optional[str]

class ScoreIn(BaseModel):
    resume_text: str
    job_description: str

class ScoreOut(BaseModel):
    score: float
