# ARes - AI Resume Parser

ARes is a Python resume parsing and scoring project. It extracts text from a PDF resume, classifies resume layout zones, detects sections, extracts candidate entities, and scores the candidate against job requirements.

## Features

- Parses PDF resumes with PyMuPDF
- Classifies resume text into layout zones
- Detects skills, experience, education, and summary sections
- Extracts candidate details such as name, email, phone, skills, and experience
- Scores candidates using must-have skills, good-to-have skills, and minimum experience

## Project Structure

```text
ai-resume-parser-ares/
|-- main.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- src/
|   |-- parser/
|   |-- extractor/
|   |-- scorer/
|   |-- utils/
|
|-- data/
|   |-- job_dataset.json
|
|-- examples/
|   |-- resumes/
|       |-- sample_resume.pdf
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

## Run

```bash
python main.py
```

The project reads `examples/resumes/sample_resume.pdf` and scores it against the sample job requirements in `main.py`.

## Pipeline

```text
PDF resume -> zones -> sections -> entities -> scoring -> ranked output
```
