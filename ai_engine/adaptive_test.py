import math
from typing import Dict, List


def irt_probability(theta: float, difficulty: float) -> float:
    """1PL Rasch model: probability of answering correctly."""
    return 1.0 / (1.0 + math.exp(-(theta - difficulty)))


def update_theta(theta: float, difficulty: float, is_correct: bool, lr: float = 0.4) -> float:
    """Update student ability estimate (theta) after each answer."""
    p = irt_probability(theta, difficulty)
    outcome = 1.0 if is_correct else 0.0
    return round(theta + lr * (outcome - p), 3)


def compute_riasec_scores(responses: List[Dict]) -> Dict[str, float]:
    """Normalize RIASEC personality scores (0–100)."""
    totals = {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0}
    counts = {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0}

    for r in responses:
        trait = r["trait"].upper()
        if trait in totals:
            totals[trait] += r["score"]
            counts[trait] += 1

    return {
        k: round((totals[k] / (counts[k] * 5)) * 100, 1) if counts[k] > 0 else 0.0
        for k in totals
    }
