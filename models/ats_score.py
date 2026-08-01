from similarity import compute_similarity
from embeddings import get_embedding
from utils.skills import compare_skills


def calculate_ats_score(
        resume_text,
        job_description
):

    # Skill matching
    skills = compare_skills(
        resume_text,
        job_description
    )


    # Generate embeddings
    resume_embedding = get_embedding(
        resume_text
    )

    jd_embedding = get_embedding(
        job_description
    )


    # Semantic similarity
    similarity = compute_similarity(
        resume_embedding,
        jd_embedding
    )


    # Final ATS score
    overall_score = round(
        (skills["match_percent"] * 0.6) +
        (similarity * 0.4),
        2
    )


    return {

        "overall_score": overall_score,

        "similarity_score": similarity,

        "skill_match_percent": skills["match_percent"],

        "matched_skills": skills["matched"],

        "missing_skills": skills["missing"]

    }