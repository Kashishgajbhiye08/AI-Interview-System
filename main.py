from questions import questions
from evaluator import evaluate_answer
from controller import should_continue


question_count = 0
confidence_score = 0
poor_answer_streak = 0


for q in questions:

    print("\nQuestion:")
    print(q["question"])

    candidate_answer = input("Your Answer: ")

    result = evaluate_answer(
        candidate_answer,
        q["answer"]
    )

    print("Evaluation:", result)

    question_count += 1


    if result == "good":
        confidence_score += 2
        poor_answer_streak = 0

    elif result == "average":
        confidence_score += 1
        poor_answer_streak = 0

    else:
        poor_answer_streak += 1


    continue_interview = should_continue(
        question_count,
        confidence_score,
        poor_answer_streak
    )


    if not continue_interview:
        break


print("\nInterview Finished")