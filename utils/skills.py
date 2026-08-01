SKILLS_DB = [
    "python", "java", "sql", "fastapi", "django", "flask",
    "pandas", "numpy", "scikit-learn", "pytorch", "tensorflow",
    "spacy", "nltk", "docker", "kubernetes", "aws", "azure", "gcp",
    "postgresql", "mysql", "mongodb", "git", "rest api", "airflow",
]

def extract_skills(text):
    text = text.lower()
    return [skill for skill in SKILLS_DB if skill in text]

def compare_skills(resume_text, jd_text):
    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(jd_text))

    matched = sorted(resume_skills & jd_skills)
    missing = sorted(jd_skills - resume_skills)
    match_percent = round(len(matched) / len(jd_skills) * 100, 1) if jd_skills else 0

    return {"matched": matched, "missing": missing, "match_percent": match_percent}
