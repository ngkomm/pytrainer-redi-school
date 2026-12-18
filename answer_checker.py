# ==========================================
# Answer Checking
# ==========================================

# Check the user's answer based on the question type
def check_answer(question, user_answer):
    if question["type"] == "Quiz":
        if user_answer == question["correct_answer"]:
            return "Correct"
        else:
            return "Incorrect"
    elif question["type"] == "Practice":
        if user_answer in question["accepted_answers"]:
            return "Correct"
        else:
            return "Incorrect"