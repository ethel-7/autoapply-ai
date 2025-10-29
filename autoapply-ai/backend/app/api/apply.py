
from fastapi import APIRouter, HTTPException, Depends
from app.schemas import ApplyIn, ApplyOut, TaskStatusOut
from app.db import SessionLocal
from app.models import Task, Base
from app.core.config import REDIS_URL, SCREENSHOT_DIR
from redis import Redis
from rq import Queue
import os

router = APIRouter()

# Ensure screenshot dir exists
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

@router.post("/api/apply", response_model=ApplyOut)
def create_apply(payload: ApplyIn):
    """Create DB task and enqueue a worker job via RQ."""
    session = SessionLocal()
    try:
        task = Task(
            candidate_name=payload.candidate_name,
            candidate_email=payload.candidate_email,
            resume_text=payload.resume_text,
            job_title=payload.job_title,
            job_description=payload.job_description,
            status='pending',
        )
        session.add(task)
        session.commit()
        session.refresh(task)

        # enqueue RQ job — the function path 'shared.tasks.process_apply_task' must be
        # importable in the worker container; the shared/ directory is mounted there.
        redis_conn = Redis.from_url(REDIS_URL)
        q = Queue(connection=redis_conn)
        # enqueue with a timeout
        q.enqueue('shared.tasks.process_apply_task', task.id, job_timeout=int(os.getenv('RQ_DEFAULT_TIMEOUT', '3600')))

        return ApplyOut(task_id=task.id, status=task.status)

    finally:
        session.close()


@router.get("/api/apply/{task_id}", response_model=TaskStatusOut)
def get_task_status(task_id: str):
    session = SessionLocal()
    try:
        task = session.query(Task).filter(Task.id == task_id).first()
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        screenshot_url = None
        if task.screenshot_path:
            # The backend serves screenshots under /static/screenshots/
            screenshot_url = f"/static/screenshots/{task.screenshot_path}"

        return TaskStatusOut(
            task_id=task.id,
            status=task.status,
            screenshot=screenshot_url,
            error_message=task.error_message,
            fit_score=task.fit_score,
        )
    finally:
        session.close()
