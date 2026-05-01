import json


def load_skills_from_json(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    skills_set = set()

    for job in data:
        for skill in job.get("Skills", []):
            skills_set.add(skill.lower().strip())

        for keyword in job.get("Keywords", []):
            skills_set.add(keyword.lower().strip())

    return list(skills_set)
