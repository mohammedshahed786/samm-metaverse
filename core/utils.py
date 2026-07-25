import fitz

SKILLS = [
    "Python",
    "Django",
    "Flask",
    "FastAPI",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "React",
    "HTML",
    "CSS",
    "Bootstrap",
    "SQL",
    "MySQL",
    "PostgreSQL",
    "SQLite",
    "MongoDB",
    "Git",
    "GitHub",
    "Docker",
    "Linux",
    "REST API",
    "Machine Learning",
    "Artificial Intelligence",
    "Data Structures",
]


def extract_resume_data(pdf_path):
    text = ""

    try:
        doc = fitz.open(pdf_path)

        for page in doc:
            text += page.get_text()

        doc.close()

    except Exception:
        return "", "Unable to extract resume."

    found_skills = []

    for skill in SKILLS:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    summary = (
        f"Candidate possesses {len(found_skills)} identified technical skills "
        "and submitted a resume successfully."
    )

    return ", ".join(found_skills), summary