
# ==========================================
# IMPORTS
# Import required modules and functions
# ==========================================

import random

from data_manager import (
    get_topics,
    filter_questions,
    load_questions,
    validate_questions
)

from answer_checker import check_answer

from results import (
    calculate_score,
    calculate_percentage,
    format_results,
    save_result 
)


# ==========================================
# PART 1: SELECT DIFFICULTY LEVEL
# Allows the user to choose Beginner or Intermediate
# ==========================================

def select_level():

    print("\n==============================")
    print("       SELECT YOUR LEVEL")
    print("==============================")

    print("1. Beginner")
    print("2. Intermediate")

    choice = input("Choose your level: ")

    if choice == "1":
        return "Beginner"

    elif choice == "2":
        return "Intermediate"

    else:
        print("Invalid choice. Please try again.")
        return None


# ==========================================
# PART 2: SELECT TOPIC
# Displays topics available for the selected level
# Allows the user to select a topic or All Topics
# All Topics randomly selects one available topic
# ==========================================

def select_topic(level, questions):

    # Get only questions belonging to the selected level
    level_questions = filter_questions(questions, level=level)

    # Get the available topics from those questions
    topics = get_topics(level_questions)

    # Repeat the menu until the user enters a valid choice
    while True:

        print("\n==============================")
        print("       SELECT YOUR TOPIC")
        print("==============================")

        # Display each available topic with a number
        for index, topic in enumerate(topics, start=1):
            print(f"{index}. {topic}")

        # Display the All Topics option
        print(f"{len(topics) + 1}. All Topics")

        choice = input("Choose your topic: ")

        # If the user selects All Topics, randomly choose one topic
        if choice == str(len(topics) + 1):

            selected_topic = random.choice(topics)

            print(f"You selected: {selected_topic}")

            return selected_topic

        # If the user enters a valid topic number, return that topic
        elif choice.isdigit() and 1 <= int(choice) <= len(topics):

            selected_topic = topics[int(choice) - 1]

            return selected_topic

        # If the input is invalid, show the menu again
        else:
            print("Invalid choice. Please try again.")


# ==========================================
# PART 3: RUN TRAINING SESSION
# Selects 3 Quiz questions and 1 Practice question
# Displays questions and collects user answers
# ==========================================

def run_training(questions, topic, level):

    # Filter questions based on selected topic and level
    selected_questions = filter_questions(
        questions,
        topic=topic,
        level=level
    )

    # Create separate empty lists for Quiz and Practice questions
    quiz_questions = []
    practice_questions = []

    # Separate questions according to their type
    for question in selected_questions:

        if question["type"] == "Quiz":
            quiz_questions.append(question)

        elif question["type"] == "Practice":
            practice_questions.append(question)

    # Check whether enough questions are available
    if len(quiz_questions) < 3 or len(practice_questions) < 1:

        print("Not enough questions available for this session.")
        return None

    # Randomly select 3 different Quiz questions
    session_questions = random.sample(quiz_questions, 3)

    # Randomly select 1 Practice question
    session_questions.append(random.choice(practice_questions))

    # Shuffle all 4 questions so their order is random
    random.shuffle(session_questions)

    # Create an empty list to store answer results
    results = []

    print("\n==============================")
    print("       START YOUR TRAINING")
    print("==============================")

    # Display each question one by one
    for index, question in enumerate(session_questions, start=1):

        print(f"\nQuestion {index}/4")
        print(question["question"])

        # If the question is a Quiz, display its four options
        if question["type"] == "Quiz":

            for option_number, option in enumerate(question["options"], start=1):
                print(f"{option_number}. {option}")

            # Accept the user's answer
            user_answer = input("Enter your answer: ").strip()

            # Convert the selected option number into the actual answer
            if user_answer.isdigit():

                option_index = int(user_answer) - 1

                if 0 <= option_index < len(question["options"]):

                    user_answer = question["options"][option_index]

        # If the question is Practice, accept a written answer
        else:

            user_answer = input("Enter your answer: ").strip()

        # Check the answer using answer_checker.py
        answer_result = check_answer(question, user_answer)

        # Store whether the answer was Correct or Incorrect
        results.append(answer_result)

        # Display feedback to the user
        if answer_result == "Correct":

            print("Correct! Well done!")

        else:

            print("Incorrect.")

            # Display the correct answer for Quiz questions
            if question["type"] == "Quiz":

                print("Correct answer:", question["correct_answer"])

            # Display accepted answers for Practice questions
            else:

                print("Accepted answers:", question["accepted_answers"])

        # Display an explanation after every question
        print("Explanation:", question["explanation"])


    # ==========================================
    # PART 4: CALCULATE FINAL SCORE
    # Counts correct answers and calculates percentage
    # ==========================================

    correct_count = calculate_score(results)

    total_count = len(results)

    percentage = calculate_percentage(correct_count, total_count)

    # Display the final training result
    print("\n==============================")
    print("       TRAINING COMPLETED")
    print("==============================")

    print(format_results(correct_count, total_count, percentage))

    # Return the training result as a dictionary
    return {
        "topic": topic,
        "level": level,
        "total_questions": total_count,
        "correct_answers": correct_count,
        "percentage": percentage
    }


# ==========================================
# PART 5: START TRAINING
# Connects all functions in the correct order
# Loads questions, validates data and starts training
# ==========================================

def start_training():

    # Load all questions from questions.json
    questions = load_questions()

    # Check whether the question data is valid
    if not validate_questions(questions):

        print("Question data is not valid. Please check questions.json.")

        return

    # Ask the user to select a difficulty level
    level = select_level()

    # Stop if the user enters an invalid level
    if level is None:
        return

    # Ask the user to select a topic
    topic = select_topic(level, questions)

    # Stop if topic selection is unsuccessful
    if topic is None:
        return

    # Start the four-question training session
    result = run_training(questions, topic, level)
    save_result(result)  