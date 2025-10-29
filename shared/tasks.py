
import os
import time
from uuid import uuid4
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker

# Import models lazily inside function to avoid heavy top-level imports.

def process_apply_task(task_id: str):
    """
    RQ worker will call this function with a task_id string.
    It will:
      - update task status to 'processing'
      - open Playwright, visit mock job site, fill form, submit
      - save screenshot to SCREENSHOT_DIR
      - update task status and screenshot path
    """
    print(f"[worker.task] Starting task {task_id}")

    # Lazy imports
    from playwright.sync_api import sync_playwright
    from app.models import Task, Base
    from sqlalchemy import text

    DATABASE_URL = os.environ.get("DATABASE_URL")
    SCREENSHOT_DIR = os.environ.get("SCREENSHOT_DIR", "/app/screenshots")
    MOCK_JOB_URL = os.environ.get("MOCK_JOB_URL", "http://mock-job-site:9000")
    HEADLESS = os.environ.get("PLAYWRIGHT_HEADLESS", "true").lower() != "false"

    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()

    try:
        # Fetch the task
        task = session.query(Task).filter(Task.id == task_id).first()
        if not task:
            print(f"[worker.task] Task {task_id} not found in DB")
            return

        task.status = "processing"
        session.commit()

        # compute a quick filename
        filename = f"screenshot-{task_id}.png"
        fullpath = os.path.join(SCREENSHOT_DIR, filename)

        # Use Playwright sync API to be simple
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=HEADLESS)
            page = browser.new_page()

            # Visit the mock job form page
            page.goto(f"{MOCK_JOB_URL}/apply")

            # Fill known fields (this mock site uses name, email, resume)
            page.fill("input[name=full_name]", task.candidate_name or "")
            page.fill("input[name=email]", task.candidate_email or "")
            # For the resume, put first 200 chars
            resume_text = (task.resume_text or "")[:200]
            page.fill("textarea[name=resume]", resume_text)

            # take a screenshot before submit
            page.screenshot(path=fullpath, full_page=True)

            # Click submit
            try:
                page.click("button[type=submit]")
            except Exception:
                # submit via form POST fallback
                page.evaluate("document.querySelector('form').submit()")

            # wait for a small time for mock site to respond
            time.sleep(1)
            page.screenshot(path=fullpath, full_page=True)
            browser.close()

        # Update task record
        task.status = "done"
        task.screenshot_path = filename
        session.commit()

        print(f"[worker.task] Finished task {task_id}, screenshot={filename}")

    except Exception as e:
        print(f"[worker.task] Error processing task {task_id}: {e}")
        try:
            task = session.query(Task).filter(Task.id == task_id).first()
            if task:
                task.status = "error"
                task.error_message = str(e)
                session.commit()
        except Exception:
            pass
    finally:
        session.close()
