from sklearn.metrics.pairwise import cosine_similarity

from models.embeddings import get_embedding


def compute_similarity(resume_text, jd_text):

    resume_embedding = get_embedding(resume_text)

    jd_embedding = get_embedding(jd_text)

    score = cosine_similarity(
        [resume_embedding],
        [jd_embedding]
    )[0][0]

    return round(score * 100, 2)