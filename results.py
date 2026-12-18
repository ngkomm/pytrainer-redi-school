import json 

# ==========================================
# Result Calculation and Formatting
# ==========================================


# Count the number of correct answers in the training session 
def calculate_score(results):
    correct_count = 0
    for result in results:
        if result == "Correct":
            correct_count += 1
    return correct_count


# Calculate the percentage of correct answers
def calculate_percentage(correct_count, total_count):
    if total_count == 0:
        return 0
    else:
        percentage = correct_count / total_count * 100
        return percentage 


# Format the training results into a readable message 
def format_results(correct_count, total_count, percentage):
    return (f"Your score: {correct_count}/{total_count} ({percentage}%)")

# ==========================================
# Results History Management
# ==========================================


# Save a new training result to the results history 
def save_result(result, filename="results.json"):
    with open(filename, "r") as res:
        history = json.load(res)
    history.append(result)
    with open(filename, "w") as res:
        json.dump(history, res)    


# Load the training results history from the JSON file
def load_results(filename="results.json"):
    with open(filename, "r") as res:
        history = json.load(res)
    return history    


# Display the training results history 
def display_results(history):
    for result in history:
        print(f"Topic: {result['topic']}")
        print(f"Level: {result['level']}")
        print(f"Total questions: {result['total_questions']}")
        print(f"Correct answers: {result['correct_answers']}")
        print(f"Percentage: {result['percentage']}")
        print("------------------------------") 