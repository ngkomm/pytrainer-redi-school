from answer_checker import check_answer

quiz_question = {
    "type": "Quiz",
    "correct_answer": "int"
}

print(check_answer(quiz_question, "int"))
print(check_answer(quiz_question, "str"))
practice_question = {
    "type": "Practice",
    "accepted_answers": ["print()", "print ()"]
}

print(check_answer(practice_question, "print()"))
print(check_answer(practice_question, "print ()"))
print(check_answer(practice_question, "input()"))