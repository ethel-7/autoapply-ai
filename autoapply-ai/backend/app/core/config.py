"""
Configuration for the backend app (loads environment variables).
"""
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
SCREENSHOT_DIR = os.getenv("SCREENSHOT_DIR", "/app/screenshots")
MOCK_JOB_URL = os.getenv("MOCK_JOB_URL", "http://mock-job-site:9000")

# Model path / settings for sentence-transformers
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# RQ settings
RQ_TIMEOUT = int(os.getenv("RQ_DEFAULT_TIMEOUT", "3600"))
