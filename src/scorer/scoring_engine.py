def score_candidate(candidate, job_req):
    score = 0

    # -------------------------
    # MUST HAVE SKILLS (60%)
    # -------------------------
    must = job_req["must_have"]
    matched_must = len([s for s in must if s in candidate["skills"]])

    if must:
        score += (matched_must / len(must)) * 60

    # -------------------------
    # GOOD TO HAVE (20%)
    # -------------------------
    good = job_req["good_to_have"]
    matched_good = len([s for s in good if s in candidate["skills"]])

    if good:
        score += (matched_good / len(good)) * 20

    # -------------------------
    # EXPERIENCE (20%)
    # -------------------------
    required_exp = job_req["min_experience"]
    candidate_exp = candidate.get("experience", 0)

    if required_exp > 0:
        if candidate_exp >= required_exp:
            score += 20
        else:
            score += (candidate_exp / required_exp) * 20

    return round(score, 2)