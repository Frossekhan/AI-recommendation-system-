"""Recommendation analytics helpers."""


def recommendation_metrics(results: list[dict]) -> dict:
    if not results:
        return {"total": 0, "eligible": 0, "average_score": 0}

    eligible = [result for result in results if result["passes_business_rules"]]
    average_score = (
        sum(result["final_score"] for result in eligible) / len(eligible)
        if eligible else 0
    )
    return {
        "total": len(results),
        "eligible": len(eligible),
        "filtered": len(results) - len(eligible),
        "average_score": round(average_score, 3),
    }

