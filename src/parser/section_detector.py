def detect_sections(zones):
    sections = {
        "skills": [],
        "experience": [],
        "education": [],
        "summary": [],
    }

    for text in zones["left"]:
        lower = text.lower()

        if "skill" in lower:
            continue
        if "page" in lower:
            continue

        sections["skills"].append(text)

    current_section = None
    combined = zones["top"] + zones["right"]

    for text in combined:
        lower = text.lower()

        if "summary" in lower:
            current_section = "summary"
            continue

        if "experience" in lower:
            current_section = "experience"
            continue

        if "education" in lower:
            current_section = "education"
            continue

        if "http" in lower or "www" in lower:
            continue

        if current_section == "experience":
            if "passionate" in lower or "seeking" in lower:
                continue
            if "hello" in lower:
                continue

            sections["experience"].append(text)

        elif current_section == "education":
            sections["education"].append(text)

        elif current_section == "summary":
            sections["summary"].append(text)

    return sections
