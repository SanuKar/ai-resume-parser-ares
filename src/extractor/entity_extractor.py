import re


def extract_name(top_zone):
    for line in top_zone:
        line = line.strip()

        if any(
            token in line.lower()
            for token in [
                "linkedin",
                "github",
                "www",
                "@",
                "skills",
                "experience",
                "education",
                "summary",
                "objective",
                "profile",
            ]
        ):
            continue

        if len(line.split()) > 4:
            continue

        if line.isupper():
            continue

        if any(char in line for char in ["(", ")", "|", "/", "\\", "-"]):
            continue

        words = line.split()
        if 1 < len(words) <= 3 and all(word.isalpha() for word in words):
            return line.title()

    return "Unknown"


def extract_email(text):
    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+", text)
    return emails[0] if emails else ""


def extract_phone(text):
    phones = re.findall(r"(?:\+91[\s-]?)?[6-9]\d{9}", text)

    cleaned = []
    for phone in phones:
        number = re.sub(r"\D", "", phone)

        if len(number) >= 10:
            cleaned.append(number[-10:])

    return list(set(cleaned))


def extract_skills(skills_section, skills_db):
    text = f" {' '.join(skills_section).lower()} "
    found = []

    for skill in skills_db:
        skill_clean = skill.lower().strip()

        if f" {skill_clean} " in text:
            found.append(skill_clean)

    noisy_skills = {"r", "bi", "ai", "it", "or"}
    found = [skill for skill in found if skill not in noisy_skills]

    aliases = {
        "ml": "machine learning",
        "dl": "deep learning",
        "powerbi": "power bi",
        "tf": "tensorflow",
        "sklearn": "scikit-learn",
    }

    normalized = [aliases.get(skill, skill) for skill in found]
    return list(set(normalized))


def extract_experience(exp_section):
    text = " ".join(exp_section).lower()
    matches = re.findall(r"(\d+)\+?\s*(years|yrs)", text)

    if matches:
        return int(matches[0][0])

    return 0


def build_candidate(sections, zones, skills_db):
    full_text = " ".join(zones["top"] + zones["left"] + zones["right"])

    return {
        "name": extract_name(zones["top"]),
        "email": extract_email(full_text),
        "phone": extract_phone(full_text),
        "skills": extract_skills(sections["skills"], skills_db),
        "experience": extract_experience(sections["experience"]),
    }
