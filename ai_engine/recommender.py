from typing import Dict, List

CAREER_CATALOG = [
    {"career": "Data Scientist", "riasec": {"I": 90, "C": 70, "R": 50}, "min_theta": 0.4},
    {"career": "Software Engineer", "riasec": {"I": 85, "R": 65, "C": 60}, "min_theta": 0.3},
    {"career": "UI/UX Designer", "riasec": {"A": 90, "S": 65, "E": 50}, "min_theta": 0.0},
    {"career": "Business Analyst", "riasec": {"E": 80, "C": 75, "S": 60}, "min_theta": 0.1},
]


def recommend_careers(riasec_scores: Dict[str, float], theta: float, top_k: int = 3) -> List[Dict]:
    results = []
    for item in CAREER_CATALOG:
        trait_matches = []
        contributions = {}
        for trait, target in item["riasec"].items():
            user_val = riasec_scores.get(trait, 0.0)
            diff_score = max(0.0, 100.0 - abs(target - user_val))
            trait_matches.append(diff_score)
            contributions[f"RIASEC_{trait}"] = round(diff_score * 0.2, 2)

        interest_score = sum(trait_matches) / len(trait_matches)
        aptitude_score = max(0.0, min(100.0, (theta - item["min_theta"] + 1.5) * 40))
        contributions["Aptitude_Theta"] = round(aptitude_score * 0.4, 2)

        final_score = round(0.6 * interest_score + 0.4 * aptitude_score, 1)

        results.append({
            "career": item["career"],
            "match_percentage": final_score,
            "explainability": contributions,
            "summary": f"Matched strongly on {', '.join(item['riasec'].keys())} traits and aptitude level."
        })

    return sorted(results, key=lambda x: x["match_percentage"], reverse=True)[:top_k]
