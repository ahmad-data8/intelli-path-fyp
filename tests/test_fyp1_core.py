import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ai_engine.adaptive_test import update_theta, compute_riasec_scores
from ai_engine.recommender import recommend_careers


def test_update_theta_increases_on_correct():
  new_theta = update_theta(0.0, 0.0, True)
  assert new_theta > 0.0


def test_update_theta_decreases_on_incorrect():
  new_theta = update_theta(0.0, 0.0, False)
  assert new_theta < 0.0


def test_riasec_normalization():
  scores = compute_riasec_scores(
      [{"trait": "I", "score": 5}, {"trait": "I", "score": 4}]
  )
  assert scores["I"] == 90.0


def test_recommender_returns_top_k_with_explainability():
  recs = recommend_careers(
      {"I": 88, "C": 70, "R": 55, "A": 30, "S": 40, "E": 45},
      theta=0.5,
      top_k=3,
  )
  assert len(recs) == 3
  assert "explainability" in recs[0]
  assert recs[0]["match_percentage"] >= recs[1]["match_percentage"]
