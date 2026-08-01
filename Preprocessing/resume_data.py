import re


def extract_resume_data(text):
    """
    Extract important information from resume text.
    Returns a structured dictionary.
    """

    resume = {
        "summary": "",
        "skills": [],
        "experience": [],
        "projects": [],
        "education": [],
        "achievements": [],
        "certifications": []
    }

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    current_section = None

    skill_keywords = {
        "python", "java", "c", "c++", "sql", "mysql",
        "html", "css", "javascript", "react",
        "nodejs", "django", "flask",
        "aws", "docker", "kubernetes",
        "git", "tensorflow", "pytorch",
        "machine learning", "deep learning",
        "nlp", "pandas", "numpy"
    }

    for line in lines:

        lower = line.lower()

        # -------- Detect Sections -------- #

        if "summary" in lower or "profile" in lower:
            current_section = "summary"
            continue

        elif "skill" in lower:
            current_section = "skills"
            continue

        elif "experience" in lower:
            current_section = "experience"
            continue

        elif "project" in lower:
            current_section = "projects"
            continue

        elif "education" in lower:
            current_section = "education"
            continue

        elif "achievement" in lower:
            current_section = "achievements"
            continue

        elif "certification" in lower:
            current_section = "certifications"
            continue

        # -------- Store Data -------- #

        if current_section == "summary":

            resume["summary"] += line + " "

        elif current_section == "skills":

            for skill in skill_keywords:

                if skill in lower and skill not in resume["skills"]:
                    resume["skills"].append(skill)

        elif current_section == "experience":

            resume["experience"].append(line)

        elif current_section == "projects":

            resume["projects"].append(line)

        elif current_section == "education":

            resume["education"].append(line)

        elif current_section == "achievements":

            resume["achievements"].append(line)

        elif current_section == "certifications":

            resume["certifications"].append(line)

    resume["summary"] = resume["summary"].strip()

    return resume