from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def evaluate_answer(candidate_answer, ideal_answer):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        [ideal_answer, candidate_answer]
    )

    similarity = cosine_similarity(
        vectors[0],
        vectors[1]
    )

    score = similarity[0][0]

    if score >= 0.3:
        return "good"

    elif score >= 0.15:
        return "average"

    else:
        return "poor"