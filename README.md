# PyTrainer — Interactive Python Learning App

## Authors

This project was developed collaboratively by [ngkomm](https://github.com/ngkomm) and [meenal-ap](https://github.com/meenal-ap) as part of the **ReDI School of Digital Integration** Python course.

> **Note:** This repository is a standalone public copy maintained by Natalia Gladysheva (`ngkomm`) for portfolio purposes.

## 1. Project Overview

**PyTrainer** is a text-based application designed to help beginners learn and practise Python. It provides interactive exercises, automatic answer checking and a simple way to track learning progress.

In addition to the application itself, the project includes a short exploratory data analysis illustrating why interactive learning tools matter for student engagement.

## 2. Main Features

Users select a difficulty level: Beginner or Intermediate. They can also choose a specific topic or select **All Topics**, allowing the application to randomly choose an available topic for the selected level.

Each training session consists of four questions:
- 3 Quiz questions with multiple-choice answers;
- 1 Practice question requiring a short written answer.

After each answer, the application provides feedback and an explanation. At the end of the session, the final score is calculated and saved in the results history. Users can also view their previous results.

## 3. Data Analysis Context (OULAD)

To ground the project in real-world data, we examined the **Open University Learning Analytics Dataset (OULAD)** covering **32,593 students**. Comparing student platform activity (clicks on learning materials) with final outcomes highlighted a clear pattern:

| Final Result | Number of Students | Average Clicks per Student |
| :--- | :---: | :---: |
| Distinction | 3,024 | 2,667 |
| Pass | 12,361 | 1,922 |
| Fail | 7,052 | 652 |
| Withdrawn | 10,156 | 314 |

While activity alone does not guarantee success, students who completed the course successfully were noticeably more active on the learning platform, reinforcing the value of interactive practice tools like **PyTrainer**.

## 4. Project Structure

The application follows a modular structure (6 modules, 21 functions), with each Python file responsible for a specific task:

- **`main.py`** — displays the main menu and starts the application.
- **`trainer.py`** — manages the training process, including topic and level selection and question flow.
- **`data_manager.py`** — loads, validates and filters question data.
- **`answer_checker.py`** — checks the user's answers.
- **`results.py`** — calculates and formats results and manages training history.
- **`question_analysis.py`** — provides additional functions for analysing questions by topic, difficulty level and question type.

## 5. Technical Implementation

The application is developed in Python. Questions and training history are stored in JSON files.

The project uses a modular design with clearly separated responsibilities. For example, the `results.py` module uses separate functions to count correct answers, calculate percentages and format the final score.

This approach improves code readability, makes individual components easier to test and supports future development. Individual functions and modules were tested using separate test files, followed by integration testing of the complete application.

## 6. How to Run

1. Clone or download this repository.
2. Make sure Python 3 is installed on your machine.
3. Run the application from the project root directory:
   ```bash
   python main.py
   ```

## 7. Presentation & Notes

- **Final Presentation:** [`pytrainer_presentation.pdf`](./pytrainer_presentation.pdf) *(update the filename/path if stored in a subfolder like `docs/`)* — covers the OULAD analysis, modular architecture, collaboration workflow, and future plans.
- **Speaker Notes:** `TEXT.odt` (presentation script).

## 8. Future Improvements

- More precise and flexible answer validation for practical questions.
- Experimenting with CSV format alongside or instead of JSON for data storage.
- Adding a graphical user interface (GUI).
- Expanding the question bank so the tool can be adapted for other subjects and topics.
