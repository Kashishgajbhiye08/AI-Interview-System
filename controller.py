MIN_QUESTIONS = 4
MAX_QUESTIONS = 7


def should_continue(
    question_count,
    confidence_score,
    poor_answer_streak
):

    # Never stop before minimum
    if question_count < MIN_QUESTIONS:
        return True

    # Stop at maximum
    if question_count >= MAX_QUESTIONS:
        return False

    # Strong candidate
    if confidence_score >= 7:
        return False

    # Repeated poor answers
    if poor_answer_streak >= 3:
        return False

    return True