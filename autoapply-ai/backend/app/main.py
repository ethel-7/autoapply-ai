
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.api import apply, score
from app.core.config import SCREENSHOT_DIR
from app.db import engine
from app.models import Base
import os

app = FastAPI(title="AutoApply AI - Backend")

# Allow frontend origin in dev (we avoid over-permissive in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# include routers
app.include_router(apply.router)
app.include_router(score.router)

# make screenshot dir
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

# mount screenshots folder to be available at /static/screenshots
app.mount("/static/screenshots", StaticFiles(directory=SCREENSHOT_DIR), name="screenshots")

# Create tables at startup
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "AutoApply AI backend up. See /docs for API."}
