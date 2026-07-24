"""Business rule checks for candidate eligibility."""


RATING_ORDER = {"Average": 1, "Good": 2, "Excellent": 3}


def passes_business_rules(candidate: dict, requirements: dict) -> tuple[bool, list[str]]:
    reasons = []
    passed = True

    min_exp = requirements.get("experience")
    if min_exp is not None and candidate["experience_years"] < min_exp:
        passed = False
        reasons.append(
            f"Experience {candidate['experience_years']}y < required {min_exp}y"
        )

    min_comm = requirements.get("communication")
    if min_comm:
        candidate_comm = candidate["feedback"]["communication"]
        if RATING_ORDER.get(candidate_comm, 0) < RATING_ORDER.get(min_comm, 0):
            passed = False
            reasons.append(
                f"Communication '{candidate_comm}' below required '{min_comm}'"
            )

    return passed, reasons

