import json

# ==========================================
# Question Data Management
# ==========================================

# Load question data from the JSON file
def load_questions():
    with open("questions.json", "r") as tr:
        questions = json.load(tr)
    return questions


# Validate the structure and required fields of all questions
def validate_questions(questions):
    required_fields = ["id", "topic", "level", "type", "question"]
    quiz_fields = ["options", "correct_answer", "explanation"]
    practice_fields = ["accepted_answers", "explanation"]
    is_valid = True

    for question in questions:
        for field in required_fields:
            if field not in question:
                is_valid = False
                print(f"Card {question.get('id', 'Unknown')} is missing required field: {field}")
            
        if 'type' not in question:
            continue

        if question['type'] == "Quiz":
            fields = quiz_fields
        elif question['type'] == "Practice":
            fields = practice_fields
        else:
            is_valid = False
            print(f"Card {question.get('id', 'Unknown')} has unknown type: {question['type']}")
            continue 

        for field in fields:
            if field not in question:
                is_valid = False
                print(f"Card {question.get('id', 'Unknown')} is missing required field: {field}")

    return is_valid


# Get a list of unique topics from the question data
def get_topics(questions):
    topics = []
    for question in questions:
        if question['topic'] not in topics:
            topics.append(question['topic'])
    return topics


# Get the available levels, optionally filtered by topic
def get_levels(questions, topic=None):
    levels = []
    for question in questions:
        if topic is None or question['topic'] == topic:
            if question['level'] not in levels:
                levels.append(question['level'])
    return levels


# Filter questions by the selected topic and level
def filter_questions(questions, topic=None, level=None):
    filtered = []

    for question in questions:
        if (topic is None or question['topic'] == topic) and (level is None or question['level'] == level):
            filtered.append(question)

    return filtered