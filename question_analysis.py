# ==========================================
# Question Analysis
# ==========================================


# Count the number of questions for each topic
def count_questions_by_topic(questions):
    questions_by_topic = {}
    for question in questions:
        if question['topic'] not in questions_by_topic:
            questions_by_topic[question['topic']] = 1
        else:
            questions_by_topic[question['topic']] += 1 
    return questions_by_topic 


# Count the number of questions for each difficulty level
def count_questions_by_level(questions):
    questions_by_level = {}
    for question in questions:
        if question['level'] not in questions_by_level:
            questions_by_level[question['level']] = 1
        else:
            questions_by_level[question['level']] += 1 
    return questions_by_level 


# Count the number of questions for each question type
def count_questions_by_type(questions):
    questions_by_type = {}
    for question in questions:
        if question['type'] not in questions_by_type:
            questions_by_type[question['type']] = 1
        else:
            questions_by_type[question['type']] += 1 
    return questions_by_type 


# Get the total number of questions
def get_total_questions(questions):
    return len(questions)