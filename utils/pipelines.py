from Preprocessing.resume_data import extract_resume_data
from models.ats_score import calculate_ats_score
from models.llm import generate_feedback
from database import save_result


def analyze_resume(
        resume_name,
        resume_text,
        job_description
):

    # 1. Extract resume information
    resume_data = extract_resume_data(
        resume_text
    )


    # 2. Calculate ATS score
    ats_result = calculate_ats_score(
        resume_text,
        job_description
    )


    # 3. Generate LLM feedback
    feedback = generate_feedback(
        resume_data,
        job_description,
        ats_result["overall_score"]
    )


    # 4. Save result
    save_result(
        resume_name,
        ats_result["overall_score"],
        ats_result["matched_skills"],
        ats_result["missing_skills"],
        feedback
    )


    # 5. Return final response
    return {

        "ats_score": ats_result["overall_score"],

        "similarity": ats_result["similarity_score"],

        "resume_data": resume_data,

        "matched_skills": ats_result["matched_skills"],

        "missing_skills": ats_result["missing_skills"],

        "feedback": feedback

    }