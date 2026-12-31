from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict

from ai_engine.adaptive_test import update_theta, compute_riasec_scores
from ai_engine.recommender import recommend_careers

app = FastAPI(
    title="Intelli Path API",
    description="AI-powered Intelligent Education Planning System (FYP-1 API)",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AnswerRequest(BaseModel):
    theta: float
    difficulty: float
    is_correct: bool


class RiasecResponse(BaseModel):
    trait: str
    score: int


class RecommendRequest(BaseModel):
    riasec_scores: Dict[str, float]
    theta: float
    top_k: int = 3


@app.get("/")
def health_check():
    return {"status": "online", "service": "Intelli Path FYP-1 API"}


@app.post("/api/v1/adaptive/next-theta")
def calculate_next_theta(payload: AnswerRequest):
    new_theta = update_theta(payload.theta, payload.difficulty, payload.is_correct)
    return {"updated_theta": new_theta}


@app.post("/api/v1/riasec/score")
def score_riasec(responses: List[RiasecResponse]):
    if not responses:
        raise HTTPException(status_code=400, detail="Responses list cannot be empty")
    scores = compute_riasec_scores([r.dict() for r in responses])
    return {"riasec_scores": scores}


@app.post("/api/v1/recommend")
def get_recommendations(payload: RecommendRequest):
    results = recommend_careers(payload.riasec_scores, payload.theta, payload.top_k)
    return {"recommendations": results}
