
from fastapi import APIRouter
from app.schemas import ScoreIn, ScoreOut
from sentence_transformers import SentenceTransformer
import numpy as np
from numpy.linalg import norm

router = APIRouter()

# Load model once per process
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    if norm(a) == 0 or norm(b) == 0:
        return 0.0
    return float(np.dot(a, b) / (norm(a) * norm(b)))

@router.post("/api/score", response_model=ScoreOut)
def score_match(payload: ScoreIn):
    """Return a cosine similarity score between resume and job description."""
    emb1 = model.encode(payload.resume_text or "", convert_to_numpy=True)
    emb2 = model.encode(payload.job_description or "", convert_to_numpy=True)
    score = cosine_sim(emb1, emb2)
    return ScoreOut(score=score)
