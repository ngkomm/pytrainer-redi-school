from data_manager import get_topics, get_levels, filter_questions, load_questions, validate_questions 
questions = [
    {"id": 1, "topic": "Python Basics", "level": "Beginner", "type": "Quiz"},
    {"id": 2, "topic": "Python Basics", "level": "Intermediate", "type": "Quiz"},
    {"id": 3, "topic": "Collections", "level": "Beginner", "type": "Practice"},
    {"id": 4, "topic": "Control Flow & Functions", "level": "Beginner", "type": "Quiz"},
    {"id": 5, "topic": "Data Handling & Visualization", "level": "Intermediate", "type": "Practice"},
    {"id": 6, "topic": "Collections", "level": "Beginner", "type": "Quiz"}
]
# print(get_topics(questions))

# print(get_levels(questions))

# print(get_levels(questions, "Python Basics"))

# print(get_levels(questions, "Collections"))

# print(filter_questions(questions))

# print(filter_questions(questions, topic="Collections"))

# print(filter_questions(questions, topic="Python Basics", level="Intermediate"))


#questions = load_questions()
#print(len(questions))
#print(validate_questions(questions))

questions = load_questions()

print("Total questions:", len(questions))
print("Valid structure:", validate_questions(questions))
print("Topics:", get_topics(questions))
print("Levels:", get_levels(questions))
print("Beginner questions:", len(filter_questions(questions, level="Beginner")))
print("Python Basics questions:", len(filter_questions(questions, topic="Python Basics")))

