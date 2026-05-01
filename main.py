from pathlib import Path
import fitz

from src.extractor.entity_extractor import build_candidate
from src.parser.section_detector import detect_sections
from src.parser.zone_classifier import classify_blocks
from src.scorer.scoring_engine import score_candidate
from src.utils.skills_loader import load_skills_from_json


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESUME_DIR = BASE_DIR / "examples" / "resumes"
SAMPLE_RESUME = RESUME_DIR / "sample_resume.pdf"


def process_resume(resume_path, skills_db, job_req):
    doc = None
    try:
        doc = fitz.open(resume_path)

        all_zones = {"top": [], "left": [], "right": [], "bottom": []}

        for page in doc:
            width = page.rect.width
            height = page.rect.height

            blocks = page.get_text("blocks")
            zones = classify_blocks(blocks, width, height)

            for key in all_zones:
                all_zones[key].extend(zones[key])

        sections = detect_sections(all_zones)
        candidate = build_candidate(sections, all_zones, skills_db)
        score = score_candidate(candidate, job_req)

        name = candidate.get("name", "Unknown")
        if not name or len(name) > 40 or name.isupper():
            name = "Unknown"

        return {
            "name": name,
            "score": score,
            "file": resume_path.name,
        }

    except Exception as exc:
        print(f"Error processing {resume_path.name}: {exc}")
        return None

    finally:
        if doc:
            doc.close()


def main():
    skills_db = load_skills_from_json(DATA_DIR / "job_dataset.json")

    job_req = {
        "role": "Data Analyst",
        "must_have": ["python", "sql", "power bi"],
        "good_to_have": ["machine learning", "excel"],
        "min_experience": 2,
    }

    resume_files = [SAMPLE_RESUME] if SAMPLE_RESUME.exists() else []

    if not resume_files:
        print("No sample resume found at examples/resumes/sample_resume.pdf")
        return

    results = []

    for resume_path in resume_files:
        result = process_resume(resume_path, skills_db, job_req)
        if result:
            results.append(result)

    results = [r for r in results if r["score"] > 0]
    ranked = sorted(results, key=lambda x: x["score"], reverse=True)

    print("\n=== RANKED CANDIDATES ===\n")

    if ranked:
        for i, r in enumerate(ranked, 1):
            print(f"{i}. {r['name']} ({r['file']}) -> Score: {r['score']}")
    else:
        print("No candidates scored above zero.")


if __name__ == "__main__":
    main()